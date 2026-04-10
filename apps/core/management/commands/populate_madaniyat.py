"""
Базадан тек гана MadaniyatCategory жана MadaniyatItem өчүрүп, кайра толтурат.
Башка тиркемелерге тийбейт.
"""

from __future__ import annotations

import re
import time
import urllib.error
import urllib.request
from urllib.parse import quote

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from apps.core.management.madaniyat_content import CATEGORIES, WM
from apps.madaniyat.models import MadaniyatCategory, MadaniyatItem

USER_AGENT = (
    "Mozilla/5.0 (compatible; KGZ-Madaniaty/1.0; "
    "+https://commons.wikimedia.org; educational)"
)

_SHORT_PAD = (
    " Бул бөлүмдө тарыхый негизи, мааниси жана азыркы колдонулушу кыскача түшүндүрүлөт."
)
_FULL_PAD = (
    "<p>Аймактык өзгөчөлүктөр жана муундан муунга өткөн оозеки маалыматтар "
    "да бул теманын толук сүрөтүн калыптандырат; кеңири изилдөө үчүн окумуштуулардын "
    "жана маданият адистеринин эмгектерине кайрылуу сунушталат.</p>"
)


def _plain_len(html: str) -> int:
    return len(re.sub(r"<[^>]+>", "", html or ""))


def _ensure_short(text: str, min_len: int = 100, max_len: int = 150) -> str:
    s = (text or "").strip()
    if len(s) < min_len:
        s = (s + _SHORT_PAD).strip()
    if len(s) > max_len:
        s = s[: max_len - 1].rstrip(" ,;") + "…"
    return s


def _ensure_full_html(html: str, min_plain: int = 400) -> str:
    h = html or ""
    while _plain_len(h) < min_plain:
        h = h + _FULL_PAD
    return h


def _fetch_bytes(url: str, timeout: int = 40) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return None
            return resp.read()
    except (urllib.error.HTTPError, urllib.error.URLError, OSError, TimeoutError):
        return None


def _placehold_item(slug: str) -> str:
    label = quote(slug.replace("-", " ")[:36], safe="")
    return f"https://placehold.co/600x400/e8ddd0/8b1a1a/png?text={label}"


def _placehold_icon(slug: str) -> str:
    label = quote(slug[:14], safe="")
    return f"https://placehold.co/200x200/e8ddd0/8b1a1a/png?text={label}"


def _content_file_from_bytes(data: bytes, base_slug: str) -> tuple[str, ContentFile]:
    if len(data) > 8 and data[:8] == b"\x89PNG\r\n\x1a\n":
        ext = "png"
    elif len(data) > 2 and data[:3] == b"\xff\xd8\xff":
        ext = "jpg"
    else:
        ext = "jpg"
    fname = f"{base_slug}.{ext}"
    return fname, ContentFile(data, name=fname)


def _download_first_image(slug: str, url_keys: list[str], delay: float) -> ContentFile | None:
    urls: list[str] = []
    for key in url_keys:
        u = WM.get(key)
        if u and u not in urls:
            urls.append(u)
    for url in urls:
        data = _fetch_bytes(url)
        time.sleep(delay)
        if data and len(data) > 800:
            _, cf = _content_file_from_bytes(data, slug)
            return cf
    data = _fetch_bytes(_placehold_item(slug))
    time.sleep(delay)
    if data and len(data) > 200:
        _, cf = _content_file_from_bytes(data, slug)
        return cf
    return None


def _download_icon(cat_slug: str, url_keys: list[str], delay: float) -> ContentFile | None:
    urls = [WM[k] for k in url_keys if WM.get(k)]
    for url in urls:
        data = _fetch_bytes(url)
        time.sleep(delay)
        if data and len(data) > 400:
            fname, cf = _content_file_from_bytes(data, f"icon-{cat_slug}")
            return cf
    data = _fetch_bytes(_placehold_icon(cat_slug))
    time.sleep(delay)
    if data and len(data) > 200:
        fname, cf = _content_file_from_bytes(data, f"icon-{cat_slug}")
        return cf
    return None


class Command(BaseCommand):
    help = "Reload ONLY madaniyat categories/items (Kyrgyz content + images)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--delay",
            type=float,
            default=0.6,
            help="Seconds between HTTP requests (reduce Wikimedia 429 rate limits).",
        )
        parser.add_argument(
            "--skip-download",
            action="store_true",
            help="Do not download images; leave photo/icon empty (templates use get_*_url placehold).",
        )

    def handle(self, *args, **options):
        delay: float = options["delay"]
        skip_dl: bool = options["skip_download"]

        MadaniyatItem.objects.all().delete()
        MadaniyatCategory.objects.all().delete()

        for cat in CATEGORIES:
            category = MadaniyatCategory(
                name=cat["name"],
                slug=cat["slug"],
                description=cat["description"],
                order=cat["order"],
            )
            if not skip_dl:
                icf = _download_icon(cat["slug"], cat.get("icon_keys", []), delay)
                if icf:
                    category.icon.save(icf.name, icf, save=False)
            category.save()

            for item in cat["items"]:
                obj = MadaniyatItem(
                    category=category,
                    title=item["title"],
                    slug=item["slug"],
                    short_description=_ensure_short(item["short"]),
                    full_description=_ensure_full_html(item["full"]),
                )
                if not skip_dl:
                    img = _download_first_image(
                        item["slug"],
                        item.get("image_keys", []),
                        delay,
                    )
                    if img:
                        obj.photo.save(img.name, img, save=False)
                obj.save()

        self.stdout.write(self.style.SUCCESS("OK: populate_madaniyat completed."))

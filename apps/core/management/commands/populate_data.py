from io import BytesIO
from pathlib import Path

from django.conf import settings
from django.contrib.sites.models import Site
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from PIL import Image

from apps.akyndar.models import Akyn, Chygarma
from apps.epostor.models import Epos, EposHero
from apps.kitepter.models import Kitep
KY_UNIT = (
    "Кыргыз элинин маданий мурасы көп кылымдык тарых менен уланат. "
    "Акындар, эпос жана каада-салттар улуттун жүзүн ачып берет. "
    "Манас эпосу дүйнөлүк мурастын алтын фондусуна кирет. "
    "Токтогул Сатылгановдун лирикалык чыгармалары элдин жүрөгүнө жакын. "
    "Чыңгыз Айтматов дүйнөлүк адабиятка кыргыз аң-сезимин таанытты. "
)


def _html_len(n: int) -> str:
    raw = (KY_UNIT * ((n // len(KY_UNIT)) + 1))[:n]
    return f"<p>{raw}</p>"


def _plain_len(n: int) -> str:
    return (KY_UNIT * ((n // len(KY_UNIT)) + 1))[:n]


def _jpg(name: str, size: tuple[int, int], color: tuple[int, int, int]) -> ContentFile:
    buf = BytesIO()
    Image.new("RGB", size, color).save(buf, format="JPEG", quality=88)
    return ContentFile(buf.getvalue(), name=name)


def _ensure_static_placeholders() -> None:
    root = Path(settings.BASE_DIR) / "static" / "images" / "placeholders"
    root.mkdir(parents=True, exist_ok=True)
    specs = [
        ("akyn_placeholder.jpg", (400, 500), (120, 40, 40)),
        ("epos_placeholder.jpg", (600, 400), (80, 30, 30)),
        ("kitep_placeholder.jpg", (400, 560), (60, 50, 90)),
        ("madaniyat_placeholder.jpg", (600, 400), (40, 80, 60)),
    ]
    for fname, size, color in specs:
        path = root / fname
        if not path.exists():
            Image.new("RGB", size, color).save(path, format="JPEG", quality=88)


class Command(BaseCommand):
    help = "Load demo data (akyndar, epics, books, madaniyat)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Delete existing demo rows and reload.",
        )

    def handle(self, *args, **options):
        _ensure_static_placeholders()
        if Akyn.objects.exists() and not options["force"]:
            self.stdout.write(
                self.style.WARNING(
                    "Data already exists. Re-run with: python manage.py populate_data --force",
                ),
            )
            return

        if options["force"]:
            Kitep.objects.all().delete()
            Chygarma.objects.all().delete()
            EposHero.objects.all().delete()
            Epos.objects.all().delete()
            Akyn.objects.all().delete()

        Site.objects.update_or_create(
            pk=1,
            defaults={"domain": "localhost:8000", "name": "KGZ Madaniaty"},
        )

        akyn_specs = [
            ("Чыңгыз Айтматов", "chyngyz-aytmatov", 1928, 2008, True),
            ("Алыкул Осмонов", "alykul-osmonov", 1915, 1950, True),
            ("Жоомарт Бөкөнбаев", "zoomart-bokonbaev", 1910, 1944, True),
            ("Токтогул Сатылганов", "toktogul-satylganov", 1864, 1933, True),
            ("Тоголок Молдо", "togolok-moldo", 1860, 1942, False),
            ("Жеңижок", "zhenijok", 1860, 1918, False),
            ("Молдо Нияз", "moldo-niyaz", 1823, 1896, False),
        ]

        chy_titles = [
            ("Тоолордун үнү", "роман", 1956),
            ("Ак кеме", "повесть", 1970),
            ("Кылым карыткан күн", "повесть", 1980),
            ("Кыялдар кагышаар чоку", "ырлар", 1962),
            ("Жолборстун көз жашы", "драма", 1986),
            ("Теңир тоолору", "ырлар", 1940),
            ("Көк асман", "ырлар", 1938),
            ("Эл үнү", "публицистика", 1942),
            ("Көчмөндөр", "поэма", 1935),
            ("Күн чыгышы", "ырлар", 1928),
        ]

        akyndar = {}
        for name, slug, by, dy, feat in akyn_specs:
            a = Akyn(
                name=name,
                slug=slug,
                birth_year=by,
                death_year=dy,
                short_bio=_plain_len(320),
                full_bio=_html_len(1200),
                is_featured=feat,
            )
            a.photo.save(f"{slug}.jpg", _jpg(f"{slug}.jpg", (400, 500), (120, 40, 40)), save=True)
            akyndar[slug] = a

        for slug, akyn in akyndar.items():
            for i, (title, genre, year) in enumerate(chy_titles[:5], start=1):
                cslug = f"{slug}-ch-{i}-{slugify(title)}"
                ch = Chygarma(
                    akyn=akyn,
                    title=title,
                    slug=cslug,
                    year=year + (hash(slug) % 5),
                    content=_html_len(520),
                    genre=genre,
                )
                ch.save()

        epos_specs = [
            ("Манас", "manas", True),
            ("Семетей", "semetey", True),
            ("Сейтек", "seytek", True),
            ("Эр Тоштюк", "er-toshtuk", False),
        ]
        eposes = {}
        for title, slug, feat in epos_specs:
            e = Epos(
                title=title,
                slug=slug,
                short_description=_plain_len(280),
                full_description=_html_len(2100),
                year_approx="орто кылымдар — XIX к.",
                is_featured=feat,
            )
            e.photo.save(f"{slug}.jpg", _jpg(f"{slug}.jpg", (600, 400), (80, 30, 30)), save=True)
            e.save()
            eposes[slug] = e

        hero_specs = [
            ("Манас баатыр", "manas-baatyr", "manas"),
            ("Аккула", "akkula", "manas"),
            ("Семетей", "semetey-hero", "semetey"),
            ("Каныкей", "kanykey", "semetey"),
            ("Сейтек", "seytek-hero", "seytek"),
            ("Эр Тоштюк", "er-toshtuk-hero", "er-toshtuk"),
        ]
        heroes = {}
        for name, hslug, ekey in hero_specs:
            epos = eposes[ekey]
            h = EposHero(
                name=name,
                slug=hslug,
                description=_html_len(600),
                epos=epos,
            )
            h.save()
            heroes[hslug] = h

        eposes["manas"].related_heroes.add(heroes["akkula"])
        eposes["semetey"].related_heroes.add(heroes["kanykey"])

        ay = akyndar["chyngyz-aytmatov"]
        al = akyndar["alykul-osmonov"]
        tb = akyndar["toktogul-satylganov"]

        books = [
            ("Жамийла", "jamila", ay, "", 1958, "повесть", True),
            ("Биринчи мугалим", "birinci-mugalim", ay, "", 1962, "повесть", True),
            ("Кылым карыткан күн", "kylym-karytkan-kun", ay, "", 1980, "роман", True),
            ("Коштошуу, Гүлсара!", "koshtoshuu-gulsara", ay, "", 1966, "повесть", False),
            ("Тоолор менен тоолор", "toolor-menen-toolor", ay, "", 1963, "повесть", False),
            ("Менин айылым", "menin-ayylim", al, "", 1940, "ырлар", True),
            ("Теңир тоолору", "tenir-tooloru-kitep", tb, "", 1935, "поэма", False),
            ("Кыргыз элинин эпосу", "kyrgyz-elinin-eposu", None, "Коллективдик эмгек", 2005, "илимий", False),
            ("Салт жана каада", "salt-zhene-kaada", None, "Маданият институту", 2012, "илимий", False),
        ]

        for title, bslug, author, free, year, genre, feat in books:
            k = Kitep(
                title=title,
                slug=bslug,
                author=author,
                author_name_free=free,
                year=year,
                short_description=_plain_len(260),
                full_description=_html_len(900),
                genre=genre,
                is_featured=feat,
            )
            k.cover.save(f"{bslug}.jpg", _jpg(f"{bslug}.jpg", (400, 560), (60, 50, 90)), save=True)
            k.save()

        self.stdout.write(self.style.SUCCESS("OK: populate_data completed."))
        self.stdout.write(
            "Madaniyat: run  python manage.py populate_madaniyat  (see apps/core/management/commands/).",
        )

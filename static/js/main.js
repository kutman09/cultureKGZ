document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".navbar-collapse .nav-link").forEach((link) => {
    link.addEventListener("click", () => {
      const nav = document.querySelector(".navbar-collapse.show");
      if (nav && window.bootstrap) {
        const instance = window.bootstrap.Collapse.getInstance(nav);
        if (instance) instance.hide();
      }
    });
  });
});

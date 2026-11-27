(function () {
  var btn = document.querySelector(".mlx-topbar-toggle");
  var nav = document.querySelector(".mlx-topbar-nav");
  if (!btn || !nav) return;
  btn.addEventListener("click", function () {
    var open = nav.classList.toggle("mlx-open");
    btn.setAttribute("aria-expanded", open ? "true" : "false");
  });
  nav.querySelectorAll("a").forEach(function (a) {
    a.addEventListener("click", function () {
      nav.classList.remove("mlx-open");
      btn.setAttribute("aria-expanded", "false");
    });
  });
})();

(function () {
  var VERSION = "1.0113";

  var NAV_ITEMS = [
    { label: "Home", href: "index.html", match: /(^|\/)index\.html$/ },
    { label: "SimPanel", href: "simpanel/index.html", match: /\/simpanel\// },
    { label: "Timeliner", href: "timeliner/index.html", match: /\/timeliner\// },
    { label: "Logix Notes", href: "notes/index.html", match: /\/notes\// },
    { label: "Logix Editor", href: "text-editor/index.html", match: /\/text-editor\// },
    { label: "visiDrive", href: "visidrive/index.html", match: /\/visidrive\// },
    { label: "visiTune", href: "visitune/index.html", match: /\/visitune\// },
    { label: "ComicsKido", href: "comicskido/index.html", match: /\/comicskido\// },
    { label: "Sourdough Master", href: "sourdough-master/index.html", match: /\/sourdough-master\// },
    { label: "Contact", href: "contact/index.html", match: /\/contact\// },
    { label: "General Privacy", href: "privacy.html", match: /(^|\/)privacy\.html$/ }
  ];

  function depthPrefix() {
    var path = (location.pathname || "").replace(/\\/g, "/");
    var parts = path.split("/").filter(Boolean);
    // Drop the filename
    if (parts.length && /\.html?$/i.test(parts[parts.length - 1])) {
      parts.pop();
    }
    // Count directory depth under site root (heuristic: first segment after host)
    // Pages live either at root or one product folder deep on GitHub Pages.
    var depth = 0;
    var script = document.querySelector('script[src*="site-nav.js"]');
    if (script && script.getAttribute("src")) {
      var src = script.getAttribute("src");
      depth = (src.match(/\.\.\//g) || []).length;
    } else if (parts.length >= 1) {
      // Fallback: product folders are one level deep
      var roots = {
        simpanel: 1,
        timeliner: 1,
        notes: 1,
        "text-editor": 1,
        visidrive: 1,
        visitune: 1,
        comicskido: 1,
        "sourdough-master": 1,
        contact: 1,
        "google-sites": 1
      };
      // Product legal/ is one level deeper than the product portal.
      if (parts.length >= 2 && parts[parts.length - 1] === "legal" && roots[parts[parts.length - 2]]) {
        depth = roots[parts[parts.length - 2]] + 1;
      } else {
        depth = roots[parts[parts.length - 1]] || (parts.length > 1 ? 1 : 0);
      }
    }
    return depth ? "../".repeat(depth) : "";
  }

  function activeLabel() {
    var path = (location.pathname || "").replace(/\\/g, "/");
    if (/\/simpanel\//i.test(path)) return "SimPanel";
    if (/\/timeliner\//i.test(path)) return "Timeliner";
    if (/\/notes\//i.test(path)) return "Logix Notes";
    if (/\/text-editor\//i.test(path)) return "Logix Editor";
    if (/\/visidrive\//i.test(path)) return "visiDrive";
    if (/\/visitune\//i.test(path)) return "visiTune";
    if (/\/comicskido\//i.test(path)) return "ComicsKido";
    if (/\/sourdough-master\//i.test(path)) return "Sourdough Master";
    if (/\/contact\//i.test(path)) return "Contact";
    if (/(^|\/)privacy\.html$/i.test(path)) return "General Privacy";
    return "Home";
  }

  function syncTopNav() {
    var nav = document.querySelector(".mlx-topbar-nav");
    if (!nav) return null;
    var prefix = depthPrefix();
    var active = activeLabel();
    var html = NAV_ITEMS.map(function (item) {
      var cls = item.label === active ? ' class="mlx-active"' : "";
      return '<a href="' + prefix + item.href + '"' + cls + ">" + item.label + "</a>";
    }).join("\n        ");
    nav.innerHTML = "\n        " + html + "\n      ";
    return nav;
  }

  function ensureVersionStamp() {
    if (document.querySelector(".mlx-site-version")) return;
    var stamp =
      '<span class="mlx-site-version" data-mlx-version="' +
      VERSION +
      '">Version ' +
      VERSION +
      "</span>";
    var host =
      document.querySelector(".mlx-doc-footer") ||
      document.querySelector(".footer-bottom") ||
      document.querySelector(".footer-inner") ||
      document.querySelector("footer");
    if (host) {
      host.insertAdjacentHTML("beforeend", stamp);
    }
  }

  var nav = syncTopNav() || document.querySelector(".mlx-topbar-nav");
  var btn = document.querySelector(".mlx-topbar-toggle");
  if (btn && nav) {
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
  }

  ensureVersionStamp();
})();

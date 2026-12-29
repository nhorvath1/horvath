(function () {
  var STORAGE_KEY = "site-theme";

  function getCurrentTheme() {
    return document.documentElement.getAttribute("data-bs-theme") === "dark"
      ? "dark"
      : "light";
  }

  function updateToggleUI(theme) {
    var icon = document.getElementById("theme-icon");
    var button = document.getElementById("theme-toggle");
    if (!icon || !button) {
      return;
    }
    if (theme === "dark") {
      icon.className = "bi bi-sun";
      button.setAttribute("aria-label", "Switch to light mode");
      button.setAttribute("title", "Switch to light mode");
    } else {
      icon.className = "bi bi-moon-stars";
      button.setAttribute("aria-label", "Switch to dark mode");
      button.setAttribute("title", "Switch to dark mode");
    }
  }

  function applyTheme(theme, persist) {
    document.documentElement.setAttribute("data-bs-theme", theme);
    if (persist) {
      try {
        localStorage.setItem(STORAGE_KEY, theme);
      } catch (e) {}
    }
    updateToggleUI(theme);
  }

  document.addEventListener("DOMContentLoaded", function () {
    updateToggleUI(getCurrentTheme());

    var button = document.getElementById("theme-toggle");
    if (button) {
      button.addEventListener("click", function () {
        var next = getCurrentTheme() === "dark" ? "light" : "dark";
        applyTheme(next, true);
      });
    }

    if (window.matchMedia) {
      var media = window.matchMedia("(prefers-color-scheme: dark)");
      var handleChange = function (event) {
        var stored = null;
        try {
          stored = localStorage.getItem(STORAGE_KEY);
        } catch (e) {}
        if (!stored) {
          applyTheme(event.matches ? "dark" : "light", false);
        }
      };
      if (typeof media.addEventListener === "function") {
        media.addEventListener("change", handleChange);
      }
    }
  });
})();

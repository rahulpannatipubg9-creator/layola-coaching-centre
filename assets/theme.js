// Apply the saved palette before the stylesheet paints the first page.
(() => {
  const key = "layola-theme";
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  const root = document.documentElement;
  const tint = document.querySelector('meta[name="theme-color"]');
  const lightTint = tint.content;
  let preference;
  let toggle;

  function apply() {
    const dark = preference ? preference === "dark" : system.matches;
    root.dataset.theme = dark ? "dark" : "light";
    tint.content = dark ? "#0a1327" : lightTint;
    if (toggle) {
      toggle.setAttribute("aria-pressed", String(dark));
      toggle.title = dark ? toggle.dataset.light : toggle.dataset.dark;
    }
  }

  function restore() {
    try {
      const value = localStorage.getItem(key);
      preference = value === "dark" || value === "light" ? value : null;
    } catch {
      // Keep any in-page choice when the browser blocks storage.
    }
    apply();
  }

  restore();
  document.addEventListener("DOMContentLoaded", () => {
    toggle = document.querySelector(".theme-toggle");
    if (!toggle) return;
    apply();
    toggle.addEventListener("click", () => {
      preference = root.dataset.theme === "dark" ? "light" : "dark";
      apply();
      try {
        localStorage.setItem(key, preference);
      } catch {
        // Switching still works on the current page.
      }
    });
  });
  system.addEventListener("change", apply);
  window.addEventListener("storage", (event) => {
    if (event.key === key || event.key === null) restore();
  });
  window.addEventListener("pageshow", (event) => {
    if (event.persisted) restore();
  });
})();

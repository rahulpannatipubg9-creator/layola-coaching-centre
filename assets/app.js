(() => {
  const te = document.documentElement.lang === "te";
  const menu = document.querySelector(".menu-toggle");
  const nav = document.getElementById("site-nav");
  const isOpen = () => menu.getAttribute("aria-expanded") === "true";
  const closeMenu = () => menu.setAttribute("aria-expanded", "false");
  menu.addEventListener("click", () =>
    menu.setAttribute("aria-expanded", String(!isOpen())),
  );
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && isOpen()) {
      closeMenu();
      menu.focus();
    }
  });
  for (const type of ["click", "focusin"]) {
    document.addEventListener(type, (event) => {
      if (!menu.contains(event.target) && !nav.contains(event.target))
        closeMenu();
    });
  }
  nav.addEventListener("click", closeMenu);
  matchMedia("(min-width: 1120px)").addEventListener("change", closeMenu);

  const form = document.querySelector("form#enquiry");
  if (form) {
    const fields = form.elements;
    const after = form.querySelector(".after");
    function syncCourseLinks() {
      for (const link of document.querySelectorAll(".languages a")) {
        link.hash = fields.course.value;
      }
    }
    fields.course.addEventListener("change", syncCourseLinks);
    function preset() {
      const slug = location.hash.slice(1);
      if (
        slug &&
        Array.from(fields.course.options).some((o) => o.value === slug)
      ) {
        fields.course.value = slug;
        syncCourseLinks();
      }
    }
    preset();
    window.addEventListener("hashchange", preset);
    function clearError(input) {
      if (!input.required) return;
      input.removeAttribute("aria-invalid");
      document.getElementById(input.id + "-err").hidden = true;
    }
    form.addEventListener("input", (event) => {
      clearError(event.target);
      after.hidden = true;
    });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const number = fields.mobile.value
        .replace(/[\s-]/g, "")
        .replace(/^(\+91|91|0)(?=\d{10}$)/, "");
      const errors = {
        course: te
          ? "కోర్సును ఎంచుకోండి."
          : "Choose a course or select “Not sure yet”.",
        name: te ? "విద్యార్థి పేరు నమోదు చేయండి." : "Enter the student’s name.",
        mobile: te
          ? "సరైన 10 అంకెల మొబైల్ నంబర్ నమోదు చేయండి."
          : "Enter a valid 10-digit Indian mobile number.",
      };
      let first;
      for (const [name, message] of Object.entries(errors)) {
        const input = fields.namedItem(name);
        clearError(input);
        if (
          name === "mobile" ? !/^[6-9]\d{9}$/.test(number) : !input.value.trim()
        ) {
          const hint = document.getElementById(input.id + "-err");
          hint.textContent = message;
          hint.hidden = false;
          input.setAttribute("aria-invalid", "true");
          first ??= input;
        }
      }
      if (first) return first.focus();
      const lines = [
        te ? "నమస్కారం లయోలా కోచింగ్ సెంటర్!" : "Hello Layola Coaching Centre!",
        "",
      ];
      for (const input of form.querySelectorAll("input,select,textarea")) {
        if (!input.value.trim()) continue;
        const value =
          input === fields.mobile
            ? number
            : input.tagName === "SELECT"
              ? input.selectedOptions[0].text
              : input.value.trim();
        const label = input.labels[0].textContent.replace(/\s*\(.*?\)$/, "");
        lines.push(label + " – " + value);
      }
      lines.push(
        "",
        te
          ? "దయచేసి ప్రవేశ ప్రక్రియ, ఫీజులు, బ్యాచ్ సమయాల వివరాలు తెలపండి."
          : "Please share the admission process, fees and available batch timings.",
      );
      after.hidden = false;
      window.open(
        form.action + "?text=" + encodeURIComponent(lines.join("\n")),
        "_blank",
        "noopener,noreferrer",
      );
    });
    form.querySelector("[type=submit]").disabled = false;
  }

  const dialog = document.getElementById("photo");
  if (dialog) {
    const photos = Array.from(document.querySelectorAll(".photo"));
    const image = dialog.querySelector("img");
    let index = 0;
    function show(n) {
      index = (n + photos.length) % photos.length;
      const source = photos[index].querySelector("img");
      image.src = source.src;
      image.alt = source.alt;
      dialog.querySelector("[aria-live]").textContent =
        index + 1 + " / " + photos.length;
    }
    photos.forEach((button, i) =>
      button.addEventListener("click", () => {
        show(i);
        dialog.showModal();
      }),
    );
    dialog
      .querySelector(".close-photo")
      .addEventListener("click", () => dialog.close());
    dialog.querySelectorAll("[data-step]").forEach((button) => {
      button.addEventListener("click", () =>
        show(index + Number(button.dataset.step)),
      );
    });
    dialog.addEventListener("keydown", (event) => {
      if (event.key === "ArrowRight") show(index + 1);
      if (event.key === "ArrowLeft") show(index - 1);
    });
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close();
    });
  }
})();

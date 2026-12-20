(function () {
  var WA = "919849740548";
  // Language is chosen by URL (/ = English, /te/ = Telugu); the page is pre-rendered in each language.
  var lang = document.documentElement.lang === "te" ? "te" : "en";

  var menu = document.querySelector(".menu-btn"), nav = document.getElementById("nav");
  menu.addEventListener("click", function () {
    var o = nav.classList.toggle("open"); menu.setAttribute("aria-expanded", String(o));
  });

  var dlg = document.getElementById("enq");
  function openEnquiry(course) {
    var f = dlg.querySelector("form");
    if (course) f.elements.course.value = course;
    if (!dlg.open) dlg.showModal();
    f.elements.name.focus();
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-enquire]");
    if (b) {
      e.preventDefault();
      if (b.classList.contains("omr-opt")) {
        document.querySelectorAll(".omr-opt.on").forEach(function (o) { o.classList.remove("on"); });
        b.classList.add("on");
      }
      openEnquiry(b.dataset.course || ""); return;
    }
    var c = e.target.closest("[data-close]");
    if (c) { var dd = c.closest("dialog"); if (dd) dd.close(); return; }
    var g = e.target.closest(".gi");
    if (g) { var lb = document.getElementById("lb"); var im = lb.querySelector("img"); im.src = g.dataset.full; im.alt = g.dataset.alt; lb.showModal(); return; }
    if (e.target.tagName === "DIALOG") e.target.close();
  });

  function err(form, field, key) {
    var el = form.querySelector("#" + form.elements[field].id + "-err");
    if (!key) { el.hidden = true; form.elements[field].removeAttribute("aria-invalid"); return false; }
    el.dataset.k = key; el.textContent = (lang === "te" ? window.TE : window.EN)[key]; el.hidden = false;
    form.elements[field].setAttribute("aria-invalid", "true"); return true;
  }

  document.querySelectorAll(".enq-form").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (n) { return form.elements[n].value.trim(); };
      var bad = false, first = null;
      ["name", "class", "course"].forEach(function (n) {
        var x = err(form, n, v(n) ? null : "err_req"); if (x && !first) first = n; bad = bad || x;
      });
      var m = v("mobile").replace(/[\s-]/g, "").replace(/^(\+91|91|0)(?=\d{10}$)/, "");
      var mx = err(form, "mobile", !m ? "err_req" : (/^[6-9]\d{9}$/.test(m) ? null : "err_mob"));
      if (mx && !first) first = "mobile"; bad = bad || mx;
      if (bad) { form.elements[first].focus(); return; }
      var lines = ["Hello Layola Coaching Centre!", "", "I would like to enquire about admission.", "",
        "Student Name: " + v("name"), "Mobile Number: " + m, "Current Class: " + v("class"), "Interested Course: " + v("course")];
      if (v("parent")) lines.push("Parent/Guardian Name: " + v("parent"));
      if (v("school")) lines.push("School/College: " + v("school"));
      if (v("batch")) lines.push("Preferred Batch Timing: " + v("batch"));
      if (v("msg")) lines.push("Message: " + v("msg"));
      lines.push("", "Please share the admission process, fees, and available batch timings.", "", "Thank you!");
      var url = "https://wa.me/" + WA + "?text=" + encodeURIComponent(lines.join("\n"));
      var w = window.open(url, "_blank");
      if (w) { try { w.opener = null; } catch (x) {} } else { window.location.href = url; }
      form.querySelector(".after").hidden = false;
    });
    form.addEventListener("input", function (e) {
      if (e.target.name) { var el = form.querySelector("#" + e.target.id + "-err"); if (el) { el.hidden = true; e.target.removeAttribute("aria-invalid"); } }
    });
  });
})();

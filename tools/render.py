"""Refresh the static English and Telugu bodies. Existing page heads own SEO metadata.

Run python3 tools/render.py from the repo root, then tools/build-pages.py.
"""

import json
import re
from html import escape, unescape
from pathlib import Path
from urllib.parse import quote

COPY = json.loads(Path("tools/copy.json").read_text())
CENTRE = json.loads(Path("tools/centre.json").read_text())
PHONE = CENTRE["telephone"]
SITE = CENTRE["url"]
# The named business listing and the routing destination have different purposes.
MAP = (
    "https://www.google.com/maps/place/Layola+Coaching+Centre/"
    "@18.7555368,79.5057365,17z/data=!3m1!4b1!4m6!3m5!"
    "1s0x3a32cfaf3103763d:0x43feb2c8c2bfd828!8m2!3d18.7555368!4d79.5057365!16s%2Fg%2F11g_qky0yr"
)
MAP_EMBED = (
    "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3777.9552276593686!"
    "2d79.5057365!3d18.755536799999998!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!"
    "3m3!1m2!1s0x3a32cfaf3103763d%3A0x43feb2c8c2bfd828!2sLayola%20Coaching%20Centre!"
    "5e0!3m2!1sen!2sin!4v1797833614222!5m2!1sen!2sin"
)
ROUTE = "https://www.google.com/maps/dir/?api=1&destination=18.7555368%2C79.5057365"
DETAILS = {
    "neet": "neet-coaching-godavarikhani",
    "jee": "iit-jee-coaching-godavarikhani",
    "eap": "eapcet-coaching-godavarikhani",
}
GROUPS = {
    "eng": (
        "engineering-medical-entrance-coaching",
        ["neet", "jeem", "jeea", "eapcet", "ecet", "polycet"],
    ),
    "school": ("school-college-coaching", ["ssc", "inter", "diploma"]),
    "other": ("other-entrance-exams", ["tsrjc", "nav", "sainik"]),
    "spoken": ("spoken-english", ["spoken"]),
}
LABELS = {
    "neet": "NEET",
    "jee": "IIT-JEE",
    "jeem": "IIT-JEE Main",
    "jeea": "IIT-JEE Advanced",
    "eapcet": "EAPCET / EAMCET",
    "eap": "EAPCET",
    "ecet": "ECET",
    "polycet": "POLYCET",
    "ssc": "SSC / Class 10",
    "inter": "Intermediate",
    "diploma": "Diploma",
    "tsrjc": "TSRJC",
    "nav": "Navodaya",
    "sainik": "Sainik School",
    "spoken": "Spoken English",
}
TE_LABELS = {
    "ssc": "SSC / 10వ తరగతి",
    "inter": "ఇంటర్మీడియట్",
    "diploma": "డిప్లొమా",
    "nav": "నవోదయ",
    "sainik": "సైనిక్ స్కూల్",
    "spoken": "స్పోకెన్ ఇంగ్లీష్",
}
NAV = {
    "index": "nav_home",
    "courses": "nav_courses",
    "about": "nav_about",
    "achievements": "nav_ach",
    "gallery": "nav_gallery",
    "contact": "nav_contact",
    "admissions": "nav_adm",
}
PATHS = {
    "arrow": "M4 12h16m-6-6 6 6-6 6",
    "down": "M12 4v16m-6-6 6 6 6-6",
    "back": "M20 12H4m6-6-6 6 6 6",
    "open": "M5 19 19 5M6 5h13v13",
    "call": "M5 3h4l2 5-3 2a13 13 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2Z",
    "pin": "M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0ZM15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0",
    "time": "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM12 6v6l4 2",
    "menu": "M3 6h18M3 12h18M3 18h18",
    "close": "M5 5l14 14M5 19 19 5",
    "moon": "M20.8 14A9 9 0 0 1 10 3.2 9 9 0 1 0 20.8 14Z",
    "sun": "M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5",
    "tick": "m4 12 5 5 11-11",
    "wa": "M3 21l1.35-4.6A9.4 9.4 0 1 1 8 20L3 21ZM8 7.5c-2.8 3 5.4 11.4 8.5 8.5l.7-1.5-3-1.5-1 1a9.2 9.2 0 0 1-3.3-3.3l1-1-1.4-3Z",
}


def icon(k):
    return f'<svg class="ic {k}" viewBox="0 0 24 24" aria-hidden="true"><path d="{PATHS[k]}"/></svg>'


def art(k):
    return f'<svg class="subject" viewBox="0 0 64 58" aria-hidden="true"><use href="{root}assets/subjects.svg#{k}"/></svg>'


def tr(en, te):
    return te if telugu else en


def label(key):
    return tr(LABELS[key], TE_LABELS.get(key, LABELS[key]))


def link(href, text, cls="link", attrs=""):
    classes = f' class="{cls}"' if cls else ""
    extra = f" {attrs}" if attrs else ""
    return f'<a{classes} href="{escape(href)}"{extra}>{text}</a>'


def whatsapp(key=None, short=False, cls="btn wa"):
    course = " " + label(key) if key else ""
    msg = tr(
        f"Hello Layola! Could you share the{course} fees and batch timings?",
        f"నమస్కారం!{course} ఫీజులు, బ్యాచ్ సమయాల వివరాలు తెలపగలరా?",
    )
    title = tr("Ask about fees", "ఫీజులు అడగండి") if short else tr("WhatsApp us", "వాట్సాప్")
    attrs = f'aria-label="{label(key)} · {title}"' if key and short else ""
    return link(
        "https://wa.me/" + PHONE[1:] + "?text=" + quote(msg, safe=""),
        icon("wa") + title,
        cls,
        attrs,
    )


def call(number=False):
    return link(
        "tel:" + PHONE,
        icon("call") + ("+91 98497 40548" if number else t["call"]),
        "phone" if number else "btn outline",
    )


def directions():
    return link(ROUTE, icon("pin") + t["directions"], "btn outline")


def reviews():
    return link(
        MAP,
        tr("See reviews on Google Maps", "Google మ్యాప్స్‌లో సమీక్షలు చూడండి") + icon("open"),
        "link map-reviews",
    )


def brand():
    return link(
        "index.html",
        f'<img width="50" height="46" src="{root}assets/mark.svg" alt=""><span lang="en">Layola<small>Coaching Centre</small></span>',
        "brand",
    )


def header():
    active = page if page in NAV else "courses"
    links = ""
    for target, k in NAV.items():
        a = 'aria-current="page"' if target == page else ""
        cls = "active" if target == active else ""
        links += link(target + ".html", t[k], cls, a)
    languages = ""
    for code, name, path in [("en", "EN", root), ("te", "తెలుగు", root + "te/")]:
        a = ' aria-current="true"' if lang == code else ""
        languages += (
            f'<a href="{path}{page}.html" lang="{code}" hreflang="{code}"{a}>{name}</a>'
        )
    enquiry = "admissions.html"
    if detail_key == "jee":
        enquiry = "#choose-batch"
    elif page == "admissions":
        enquiry = "#enquiry"
    elif detail_key:
        enquiry += "#" + ("eapcet" if detail_key == "eap" else detail_key)
    return f'''<a href="#main" class="skip">{t["skip"]}</a>
<header><div class="wrap bar">{brand()}
<button class="menu-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="{t["menu"]}">{icon("menu")}{icon("close")}</button>
<nav id="site-nav" aria-label="{tr("Main", "ప్రధాన మెనూ")}">{links}</nav>
<div class="languages" role="group" aria-label="{t["lang_aria"]}">{languages}</div>
<button type="button" class="theme-toggle" aria-label="{tr("Dark mode", "డార్క్ మోడ్")}" aria-pressed="false"
 data-dark="{tr("Switch to dark mode", "డార్క్ మోడ్‌కు మార్చండి")}" data-light="{tr("Switch to light mode", "లైట్ మోడ్‌కు మార్చండి")}">{icon("moon")}{icon("sun")}</button>
{link(enquiry, t["enquire_now"] + icon("open"), "btn head-btn")}</div></header>'''


def footer():
    links = "".join(link(p + ".html", t[k], "") for p, k in NAV.items())
    return f"""<footer><div class="wrap foot">
<div>{brand()}<p>{t["foot"]}</p></div>
<div class="foot-links">{links}</div>
<div><p>{link(MAP, t["addr"], "")}</p>{call(True)}</div>
<small>© 1998–2026 {t["rights"]}</small></div></footer>
"""


def admission_link(key=None):
    url = "admissions.html" + ("#" + key if key else "")
    return link(url, t["form_h"] + icon("arrow"), "btn")


def band():
    return f"""<section class="band"><div class="wrap row">
<div><h2>{tr("Questions about joining?", "ప్రవేశం గురించి సందేహాలున్నాయా?")}</h2>
<p>{tr("Ask about fees, batch timings or the admission process.", "ఫీజులు, బ్యాచ్ సమయాలు, ప్రవేశ ప్రక్రియ గురించి అడగండి.")}</p></div>
{admission_link(detail_key)}</div></section>"""


def questions():
    if page == "index":
        return [(f"q{i}", f"a{i}") for i in (6, 9, 1, 2, 3, 4, 5, 7, 8)]
    if detail_key:
        return [(detail_key + "_q", detail_key + "_a"), ("q6", "a6"), ("q1", "a1")]
    return []


def faq():
    items = "".join(
        f"<details><summary>{t[q]}</summary><p>{t[a]}</p></details>"
        for q, a in questions()
    )
    return f'<section class="section"><div class="wrap questions"><h2>{t["faq_h"]}</h2><div class="faq">{items}</div></div></section>'


def finder():
    choices = ""
    for k in ["neet", "jee", "eap", "ssc", "inter", "spoken"]:
        url = (
            DETAILS[k] + ".html"
            if k in DETAILS
            else GROUPS["spoken" if k == "spoken" else "school"][0] + ".html#" + k
        )
        choices += link(
            url, art(k) + f"<span>{label(k)}</span>", "choice", f'data-subject="{k}"'
        )
    return f"""<section id="courses" class="finder"><div class="wrap">
<div class="row"><h2>{tr("Find your course", "మీ కోర్సును ఎంచుకోండి")}</h2>
{link("courses.html", tr("All 13 courses", "మొత్తం 13 కోర్సులు") + icon("arrow"))}</div>
<div class="choices">{choices}</div></div></section>"""


def feature_list():
    return (
        '<ul class="features">'
        + "".join(
            f"<li>{icon('tick')}<div><h3>{t['f' + str(i)]}</h3><p>{t['f' + str(i) + 'd']}</p></div></li>"
            for i in (5, 2, 3, 4, 1)
        )
        + "</ul>"
    )


def director():
    return f'''<div class="director"><img src="{root}img/director.webp" width="340" height="524" alt="{t["dir_name"]}" loading="lazy">
<div><h3>{t["dir_name"]}</h3><p>{t["dir_role"]}<br>{t["dir_q"]}</p>{link("about.html", t["nav_about"] + icon("arrow")) if page == "index" else ""}</div></div>'''


def archive():
    return f"""<p>{t["ach_note"]}</p><dl class="archive"><dt>{t["ach2"]}</dt><dd>{t["ach2d"]}</dd><dt>{t["ach1"]}</dt><dd>{t["ach1d"]}</dd></dl>"""


def home():
    title = tr(
        "Guiding students<br> in Godavarikhani<br> <span>since 1998</span>",
        "<span>1998 నుండి</span><br> గోదావరిఖనిలో కోచింగ్",
    )
    desc = tr(
        "Layola Coaching Centre offers classroom coaching for NEET, IIT-JEE, EAPCET, SSC, Intermediate and Spoken English.",
        "లయోలా కోచింగ్ సెంటర్‌లో NEET, IIT-JEE, EAPCET, SSC, ఇంటర్మీడియట్, స్పోకెన్ ఇంగ్లీష్ తరగతులు నిర్వహిస్తాం.",
    )
    return f'''<section class="welcome"><div class="hero wrap">
<div><h1>{title}</h1><p>{desc}</p>
<div class="actions">{link("#courses", tr("Explore courses", "కోర్సులు చూడండి") + icon("down"), "btn")}{whatsapp()}</div>
<div class="location">{link(MAP, icon("pin") + tr("Markandeya Colony", "మార్కండేయ కాలనీ"), "place")}
<span>{icon("time")}{tr("Daily, 9 AM – 9 PM", "రోజూ ఉదయం 9 – రాత్రి 9")}</span></div></div>
<div class="sketch"><img class="study" src="{root}img/study.webp" alt="" width="1200" height="900" fetchpriority="high"></div></div></section>
{finder()}
<section class="section"><div class="wrap split why">
<div><h2>{t["fac_h"]}</h2>{feature_list()}</div>
<div class="photos">{gallery_photo("01")}{gallery_photo("04")}{gallery_photo("07")}
{link("gallery.html", t["view_gallery"] + icon("arrow"))}</div></div></section>
<section class="section wash"><div class="wrap split">
<div><h2>{t["dir_h"]}</h2>{director()}</div>
<div><h2>{t["ach_prev"]}</h2>{archive()}{link("achievements.html", t["view_all"] + icon("arrow"))}</div>
</div></section>
<section id="find"><div class="wrap row visit"><div><h2>{t["find_h"]}</h2><p>{t["addr"]}<br>{t["hours_v"]}</p>{reviews()}</div>
<div class="actions">{directions()}{call(True)}</div></div></section>
{faq()}{band()}'''


def gallery_photo(n):
    info = {
        "01": (
            960,
            720,
            "Students smiling during a classroom gathering",
            "తరగతి గదిలో నవ్వుతున్న విద్యార్థులు",
        ),
        "02": (
            720,
            960,
            "Two students performing on Farewell Day",
            "వీడ్కోలు వేడుకలో ఇద్దరు విద్యార్థుల ప్రదర్శన",
        ),
        "04": (
            810,
            1080,
            "A speaker addressing the farewell gathering",
            "వీడ్కోలు సభలో ప్రసంగం",
        ),
        "06": (
            720,
            960,
            "Group seated on classroom benches",
            "తరగతి గదిలో బెంచీలపై కూర్చున్న బృందం",
        ),
        "07": (
            960,
            720,
            "Students at a Layola classroom gathering",
            "లయోలా తరగతి గదిలో విద్యార్థులు",
        ),
    }
    w, h, en, te = info[n]
    return f'<button class="photo" type="button" aria-haspopup="dialog"><img src="{root}img/photo_{n}.webp" alt="{tr(en, te)}" width="{w}" height="{h}" loading="lazy"></button>'


def lightbox():
    return f'''<dialog id="photo" aria-label="{tr("Gallery", "గ్యాలరీ")}">
<button class="close-photo" aria-label="{t["close"]}">{icon("close")}</button>
<img alt=""><div class="captions">
<button data-step="-1" aria-label="{tr("Previous photo", "ముందు ఫొటో")}">{icon("back")}</button>
<span aria-live="polite"></span>
<button data-step="1" aria-label="{tr("Next photo", "తదుపరి ఫొటో")}">{icon("arrow")}</button>
</div></dialog>'''


def section(title, content, extra=""):
    return f'<section class="section {extra}"><div class="wrap"><h1>{title}</h1>{content}</div></section>'


def course_list(group, all_groups):
    target, keys = GROUPS[group]
    title = (
        f"<h2>{link(target + '.html', t['g_' + group] + icon('arrow'), 'group')}</h2>"
        if all_groups
        else ""
    )
    rows = []
    for k in keys:
        target_key = {"jeem": "jee", "jeea": "jee", "eapcet": "eap"}.get(k, k)
        href = (
            DETAILS[target_key] + ".html"
            if target_key in DETAILS
            else target + ".html#" + k
        )
        name = label(k)
        if target_key in DETAILS or all_groups:
            name = link(href, name + icon("open"), "course-name")
        h = "h3" if all_groups else "h2"
        rows.append(f'''<article class="course" id="{k}" data-subject="{target_key}"><{h}>{name}</{h}>
<p>{t["c_" + k]}</p>{whatsapp(k, True, "link fees")}</article>''')
    return f'<div class="grouping" id="group-{group}">{title}{"".join(rows)}</div>'


def courses(group=None):
    if group:
        intro = (
            f'{back}<h1>{t["g_" + group]}</h1><p class="lead">{t["gp_" + group]}</p>'
        )
        rows = course_list(group, False)
    else:
        jumps = "".join(link("#group-" + k, t["g_" + k], "jump") for k in GROUPS)
        intro = f'<h1>{t["courses_h"]}</h1><div class="jumps">{jumps}</div>'
        rows = "".join(course_list(k, True) for k in GROUPS)
    return f'''<section class="catalogue"><div class="catalogue-intro" data-subject="{group or "all"}">
<div class="wrap">{intro}</div></div><div class="wrap">{rows}</div></section>'''


def detail(k):
    choices = ["jeem", "jeea"] if k == "jee" else [k if k == "neet" else "eapcet"]
    if k == "jee":
        primary = link(
            "#choose-batch", tr("Choose JEE batch", "బ్యాచ్ ఎంచుకోండి") + icon("down"), "btn"
        )
        forms = "".join(
            link("admissions.html#" + c, label(c) + icon("arrow"), "btn outline")
            for c in choices
        )
        follow_up = f'<h3 id="choose-batch">{t["form_h"]}</h3><div class="actions">{forms}</div>'
    else:
        primary = admission_link(choices[0])
        follow_up = ""
    top = f"""<div class="intro"><div>
<h1>{t[k + "_h1"]}</h1><p class="lead">{t[k + "_p"]}</p>
<div class="actions">{primary}{whatsapp(k)}</div></div>{art(k)}</div>"""
    return f"""<section class="section course-intro" data-subject="{k}"><div class="wrap">{back}{top}</div></section>
<section class="section wash"><div class="wrap split"><div><h2>{t["exam_h"]}</h2><p>{t[k + "_ex"]}</p>
{follow_up}</div>
<div><h2>{t["what_h"]}</h2>{feature_list()}</div></div></section>
{faq()}"""


def admissions():
    def field(name, key, control, required=False):
        return f'''<div class="field"><label for="{name}">{t[key]}</label>
{control.replace("CONTROL", f'id="{name}" name="{name}"' + (f' required aria-describedby="{name}-err"' if required else ""))}
{f'<p id="{name}-err" class="error" role="alert" hidden></p>' if required else ""}</div>'''

    def options(items):
        return (
            '<select CONTROL><option value="">'
            + t["select"]
            + "</option>"
            + "".join(f'<option value="{k}">{v}</option>' for k, v in items)
            + "</select>"
        )

    names = [(k, label(k)) for _, keys in GROUPS.values() for k in keys] + [
        ("unsure", t["co_unsure"])
    ]
    required = field("course", "l_course", options(names), True)
    required += field(
        "name", "l_name", '<input CONTROL autocomplete="name" maxlength="80">', True
    )
    required += field(
        "mobile",
        "l_mobile",
        '<input CONTROL autocomplete="tel" type="tel" inputmode="tel" maxlength="20">',
        True,
    )
    optional = field(
        "class", "l_class", options([(i, t[f"cl{i}"]) for i in range(1, 8)])
    )
    optional += field(
        "batch", "l_batch", options([(i, t[f"b{i}"]) for i in range(1, 6)])
    )
    optional += field("parent", "l_parent", '<input CONTROL maxlength="80">')
    optional += field("school", "l_school", '<input CONTROL maxlength="120">')
    optional += field(
        "msg", "l_msg", '<textarea CONTROL rows="3" maxlength="500"></textarea>'
    )
    intro = tr(
        "For fees and batch timings, you can ask us directly. To include student details, use the admission enquiry form.",
        "ఫీజులు, బ్యాచ్ సమయాల కోసం నేరుగా సంప్రదించండి. విద్యార్థి వివరాలు పంపేందుకు ప్రవేశ విచారణ ఫారం నింపండి.",
    )
    return f"""<section class="section"><div class="wrap split admission">
<div><h1>{t["adm_h"]}</h1><p class="lead">{intro}</p><div class="actions">{whatsapp()}{call()}</div>
<p class="hours">{icon("time")}{t["hours_v"]}</p></div>
<form id="enquiry" action="https://wa.me/{PHONE[1:]}" method="post" novalidate>
<h2>{t["form_h"]}</h2><p>{t["form_intro"]}</p>
{required}
<details><summary>{tr("Add more details (optional)", "మరిన్ని వివరాలు (ఐచ్ఛికం)")}</summary>{optional}</details>
<button class="btn wa" type="submit" disabled>{icon("wa")}{t["submit"]}</button>
<noscript>{tr("Use the WhatsApp link above to contact us directly.", "పై వాట్సాప్ లింక్ ద్వారా సంప్రదించండి.")}</noscript>
<p class="after" role="status" hidden>{tr("In WhatsApp, review your message and tap Send. If it didn’t open, call us.", "వాట్సాప్‌లో మీ సందేశాన్ని చూసి Send నొక్కండి. వాట్సాప్ తెరుచుకోకపోతే మాకు కాల్ చేయండి.")}</p>
</form></div></section>"""


def content():
    if page == "index":
        return home()
    if page == "courses":
        return courses() + band()
    if page == "admissions":
        return admissions()
    if page == "about":
        return (
            section(
                t["about_h"],
                f"""<div class="split"><div><h2>{t["hist_h"]}</h2><p>{t["hist_p"]}</p>
<h2>{t["appr_h"]}</h2><p>{t["appr_p"]}</p>{link("courses.html", t["all_courses"] + icon("arrow"))}</div>
<div><h2>{t["faculty_h"]}</h2>{director()}</div></div>""",
                "about",
            )
            + band()
        )
    if page == "achievements":
        return section(t["ach_h"], f'<div class="reading">{archive()}</div>') + band()
    if page == "gallery":
        return (
            section(
                t["gal_h"],
                f'<p>{t["gal_sub"]}</p><div class="gallery">'
                + "".join(gallery_photo(n) for n in ("01", "02", "04", "06", "07"))
                + "</div>",
            )
            + band()
        )
    if page == "contact":
        return (
            section(
                t["contact_h"],
                f'''<div class="split contact"><div><h2>{t["visit_h"]}</h2>
<p>{t["addr"]}</p><p>{t["plus_code"]} <bdi lang="en">QG44+67 Ramagundam</bdi></p>
<h2>{t["hours_h"]}</h2><p>{t["hours_v"]}</p><p>{t["visit_note"]}</p>
<h2>{t["phone_l"]}</h2>{call(True)}<div class="actions">{directions()}{whatsapp()}</div></div>
<div><iframe class="map" title="{t["find_h"]}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>{reviews()}</div></div>''',
            )
            + band()
        )
    if detail_key:
        return detail(detail_key)
    group = next(k for k, (name, keys) in GROUPS.items() if page == name)
    return (
        courses(group)
        + f'<section class="section wash"><div class="wrap split"><h2>{t["what_h"]}</h2>{feature_list()}</div></section>'
        + band()
    )


def local_graph(prefix, previous):
    """Link each translation to the same centre and its real Maps profile."""
    canonical = re.search(r'rel="canonical" href="([^"]+)"', prefix)[1]
    local = SITE + ("te/" if telugu else "")
    org = {"@id": CENTRE["@id"]}
    site = {"@id": SITE + "#website"}
    page_type = {"about": "AboutPage", "contact": "ContactPage"}.get(page, "WebPage")
    graph = [
        {
            "@type": page_type,
            "@id": canonical + "#page",
            "url": canonical,
            "name": unescape(re.search(r"<title>(.*?)</title>", prefix)[1]),
            "description": unescape(
                re.search(r'name="description" content="([^"]+)"', prefix)[1]
            ),
            "inLanguage": lang,
            "about": org,
            "isPartOf": site,
        }
    ]
    if page == "index":
        graph.append(
            {
                **site,
                "@type": "WebSite",
                "url": SITE,
                "name": CENTRE["name"],
                "inLanguage": ["en", "te"],
                "publisher": org,
            }
        )
    else:
        graph.extend(item for item in previous if item["@type"] == "BreadcrumbList")

    centre = {**CENTRE, "hasMap": MAP, "sameAs": [MAP]}
    offers = []
    for target, keys in GROUPS.values():
        for key in keys:
            exam = {"jeem": "jee", "jeea": "jee", "eapcet": "eap"}.get(key, key)
            destination = DETAILS.get(exam, target + "#" + key)
            course = {
                "@type": "Course",
                "@id": SITE + "courses#" + key,
                "name": label(key),
                "url": local + destination,
            }
            if page == "index":
                offers.append({"@type": "Offer", "itemOffered": course})
            if page in ("courses", target, DETAILS.get(exam)):
                graph.append(
                    {
                        **course,
                        "provider": org,
                        "description": t[detail_key + "_p"]
                        if detail_key
                        else t["c_" + key],
                    }
                )
    if offers:
        centre["hasOfferCatalog"] = {
            "@type": "OfferCatalog",
            "name": t["nav_courses"],
            "url": local + "courses",
            "itemListElement": offers,
        }
    graph.append(centre)
    if questions():
        graph.append(
            {
                "@type": "FAQPage",
                "inLanguage": lang,
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": t[q],
                        "acceptedAnswer": {"@type": "Answer", "text": t[a]},
                    }
                    for q, a in questions()
                ],
            }
        )
    return graph


def page_head(old):
    # Preserve page metadata, verification, language links and breadcrumb paths.
    prefix = old.split('<meta name="theme-color"')[0]
    data = json.loads(
        re.search(
            r'<script type="application/ld\+json">(.*?)</script>', old, re.DOTALL
        )[1]
    )
    data["@graph"] = local_graph(prefix, data["@graph"])
    schema = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    preload = "noto-sans-telugu" if telugu else "bricolage-grotesque"
    return (
        prefix
        + f'''<meta name="theme-color" content="#10265e">
<link rel="icon" href="{root}assets/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="{root}assets/{preload}.woff2" crossorigin>
<script src="{root}assets/theme.js"></script>
<link rel="stylesheet" href="{root}assets/style.css">
<script type="application/ld+json">{schema}</script></head>'''
    )


for lang, t in COPY.items():
    telugu = lang == "te"
    root = "../" if telugu else ""
    back = link("courses.html", icon("back") + t["all_courses"], "link back")
    for page in [*NAV, *DETAILS.values(), *(pair[0] for pair in GROUPS.values())]:
        file = Path("te" if telugu else ".", page + ".html")
        detail_key = next((k for k, url in DETAILS.items() if url == page), None)
        body = content()
        quick = (
            ""
            if page == "admissions"
            else f'<div class="quick">{call()}{whatsapp(detail_key)}</div>'
        )
        html = f'''{page_head(file.read_text())}
<body class="page-{page}">
{header()}
<div class="scroll-area"><main id="main" tabindex="-1">{body}</main>
{footer()}</div>
{quick}
{lightbox() if page in ("index", "gallery") else ""}
<script src="{root}assets/app.js" defer></script>
</body></html>
'''
        file.write_text(html)

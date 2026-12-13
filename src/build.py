"""Builds index.html and projects/*.html from content.py.  Run:  python3 src/build.py"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import SITE, HOME, PROJECTS, EXPERIENCE, SKILLS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape


def acronym(p):
    return "".join(w[0] for w, _ in p["name"]).upper()


def expansion(p):
    return " ".join((f"{f} {w}" if f else w) for w, f in p["name"]).replace("- ", "-")


def frame(src, alt, cls="frame"):
    # Shows a labelled grid placeholder until the image file exists.
    return (f'<div class="{cls}" data-file="{e(src)}">'
            f'<img src="{e(src)}" alt="{e(alt)}" loading="lazy" onerror="this.remove()"></div>')


def page(title, desc, body, depth=0, current=""):
    up = "../" * depth
    nav = [("Projects", f"{up}index.html#projects"), ("Experience", f"{up}index.html#experience"),
           ("Resume", f"{up}{SITE['resume']}"), ("Contact", f"{up}index.html#contact")]
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if n == current else ""}>{n}</a>' for n, h in nav)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<link rel="preload" href="{up}assets/fonts/archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/css/style.css">
<link rel="icon" href="{up}assets/img/favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="wrap">
<a class="mark" href="{up}index.html">{e(SITE['name'])}</a>
<nav aria-label="Main">{links}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot" id="contact"><div class="wrap">
<h2>Let's build something.</h2>
<div class="links">
<a href="mailto:{SITE['email']}">{SITE['email']}</a>
<a href="{SITE['linkedin']}">LinkedIn</a>
<a href="{up}{SITE['resume']}">Resume (PDF)</a>
</div>
<small>{e(SITE['location'])}</small>
</div></footer>
</body>
</html>
"""


def paragraphs(items, depth):
    out, bullets = [], []
    for t in items:
        if t.startswith("• "):
            bullets.append(f"<li>{e(t[2:])}</li>")
            continue
        if bullets:
            out.append("<ul>" + "".join(bullets) + "</ul>")
            bullets = []
        if t.startswith("TODO:"):
            out.append(f'<p class="todo">{e(t)}</p>')
        elif t.startswith("LINK:"):
            _, href, label = t.split(":", 2)
            out.append(f'<p><a class="btn line-dark" href="{"../" * depth}{e(href)}">{e(label)}</a></p>')
        else:
            out.append(f"<p>{e(t)}</p>")
    if bullets:
        out.append("<ul>" + "".join(bullets) + "</ul>")
    return "".join(out)


def build_project(i, p):
    img = f"../assets/img/{p['slug']}/"
    dec = "".join(
        f'<li><span class="l" aria-hidden="true">{e(w[0].upper())}</span>'
        f'<span class="w">{f"<small>{e(f)}</small>" if f else ""}{e(w)}</span></li>'
        for w, f in p["name"])
    meta = [("Context", p["context"]), ("My role", p["role"]), ("When", p["when"]), ("Tools", p["tools"])]
    meta_html = "".join(f"<dt>{k}</dt><dd>{e(v)}</dd>" for k, v in meta if v)

    secs = []
    for head, content in p["sections"]:
        if content == "SPECS":
            inner = '<dl class="specs">' + "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in p["specs"]) + "</dl>"
        else:
            inner = paragraphs(content, 1)
        secs.append(f'<section class="p-sec"><h2>{e(head)}</h2><div class="txt">{inner}</div></section>')

    gal = "".join(f"<figure>{frame(img + f, c)}<figcaption>{e(c)}</figcaption></figure>" for f, c in p["gallery"])
    if gal:
        secs.append(f'<section class="p-sec"><h2>Gallery</h2><div class="gallery">{gal}</div></section>')

    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    nxt = (f'<nav class="next" aria-label="More projects">'
           f'<a href="{prev_p["slug"]}.html"><span class="dir">Previous</span><span class="acr">{acronym(prev_p)}</span></a>'
           f'<a href="{next_p["slug"]}.html" style="text-align:right"><span class="dir">Next</span><span class="acr">{acronym(next_p)}</span></a></nav>')

    lead_src, lead_alt = p["lead_img"]
    body = f"""
<section class="p-hero"><div class="wrap">
<ul class="decoder" aria-label="{e(acronym(p))}: {e(expansion(p))}">{dec}</ul>
<div>
<h1>{e(p['title'])}</h1>
<p class="summary">{e(p['summary'])}</p>
<dl class="meta">{meta_html}</dl>
</div>
</div></section>
<div class="wrap" style="margin-top:clamp(2rem,5vw,3.5rem)"><figure class="lead-fig">{frame(img + lead_src, lead_alt)}</figure></div>
<div class="p-body"><div class="wrap">
{''.join(secs)}
{nxt}
</div></div>"""
    title = f"{acronym(p)}: {p['title']} | {SITE['name']}"
    with open(os.path.join(ROOT, "projects", f"{p['slug']}.html"), "w") as fh:
        fh.write(page(title, p["summary"], body, depth=1))


def build_home():
    stack = "".join(
        f'<li><a href="projects/{p["slug"]}.html"><span class="name">{acronym(p)}</span>'
        f'<span class="what">{e(p["title"])}</span></a></li>' for p in PROJECTS)
    rows = "".join(
        f'<li><a class="row" href="projects/{p["slug"]}.html">'
        f'<div><span class="acr">{acronym(p)}</span><span class="exp">{e(expansion(p))}</span></div>'
        f'<div><h3>{e(p["title"])}</h3><p>{e(p["card"])}</p>'
        f'<p class="ctx">{e(p["context"])}{", " + e(p["when"]) if p["when"] else ""}</p></div>'
        f'{frame("assets/img/" + p["slug"] + "/" + p["lead_img"][0], "", "frame thumb")}'
        f'</a></li>' for p in PROJECTS)
    jobs = "".join(
        f'<li><div class="when">{e(j["when"])}</div><div><h3>{e(j["org"])}</h3>'
        f'<p class="role">{e(j["role"])}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in j["points"])}</ul></div></li>'
        for j in EXPERIENCE)
    skills = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in SKILLS)

    body = f"""
<section class="hero"><div class="wrap">
<div>
<h1>Keith<br>Biteng</h1>
<p class="lede">{e(HOME['lede'])}</p>
<p class="sub">{e(HOME['sub'])}</p>
<div class="actions">
<a class="btn solid" href="#projects">See projects</a>
<a class="btn line" href="{SITE['resume']}">Download resume</a>
</div>
</div>
<nav aria-label="Projects"><ul class="stack">{stack}</ul></nav>
</div></section>

<section class="block" id="projects"><div class="wrap">
<div class="head"><h2>Projects</h2><p>{e(HOME['projects_intro'])}</p></div>
<ul class="index">{rows}</ul>
</div></section>

<section class="block" id="experience"><div class="wrap">
<div class="head"><h2>Experience</h2><p>Internships in robotics, consumer hardware, and aerospace, plus three years of research and teaching at UTRGV.</p></div>
<ul class="jobs">{jobs}</ul>
</div></section>

<section class="block" id="skills"><div class="wrap">
<div class="head"><h2>Tools</h2><p>What I reach for, grouped by the kind of work.</p></div>
<dl class="skills">{skills}</dl>
</div></section>

<section class="block" id="education"><div class="wrap">
<div class="head"><h2>Education</h2><p></p></div>
<ul class="jobs">
<li><div class="when">May 2027</div><div><h3>The University of Texas at Austin</h3><p class="role">M.S. Mechanical Engineering, Dynamic Systems and Control. GPA 4.0</p></div></li>
<li><div class="when">Dec 2024</div><div><h3>The University of Texas Rio Grande Valley</h3><p class="role">B.S. Mechanical Engineering. GPA 3.8</p></div></li>
</ul>
</div></section>"""
    with open(os.path.join(ROOT, "index.html"), "w") as fh:
        fh.write(page(f"{SITE['name']} | Mechanical Design Engineer", HOME["lede"], body, current=""))


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "projects"), exist_ok=True)
    for i, p in enumerate(PROJECTS):
        os.makedirs(os.path.join(ROOT, "assets", "img", p["slug"]), exist_ok=True)
        build_project(i, p)
    build_home()
    print("Built index.html and", len(PROJECTS), "project pages.")

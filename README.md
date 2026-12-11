# keithbiteng.github.io

Plain HTML and CSS, no framework. GitHub Pages serves it as is.

## Put it online
1. Make a public GitHub repo named exactly `keithbiteng.github.io` (use your GitHub username if it's different).
2. Upload everything in this folder to the repo (or `git push` it).
3. Repo Settings > Pages > Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
4. The site goes live at https://keithbiteng.github.io in a minute or two.

## Add your photos
Every image box shows the file name it expects. Drop a JPG with that exact name into that folder and it shows up. Landscape 4:3 works best (the first photo on each project page is cropped wide, about 2:1). Keep files under ~500 KB each.

```
assets/img/swish/
  hero.jpg                 SWISH, ready for competition
  cad-assembly.jpg         Top-level CAD assembly
  catapult-cad.jpg         Catapult shooting mechanism in CAD
  catapult-prototype.jpg   Assembled catapult prototype
assets/img/climb/
  hero.jpg                 Top-level CAD assembly
  cad-assembly.jpg         Top-level CAD assembly
  prototype-1.jpg          Assembled prototype 1
assets/img/strain/
  hero.jpg                 The finished micro-tensile tester
  cad-assembly.jpg         Top-level CAD assembly
  components.jpg           Components laid out and labeled
  nanofiber-test.jpg       Nanofiber sample during a test
  nanofiber-after.jpg      Nanofiber tissue after the test
assets/img/unfold/
  hero.jpg                 The mockup solar array
  joint-1.jpg              Joint iteration
  joint-2.jpg              Joint iteration
  joint-3.jpg              Joint iteration
  joint-4.jpg              Joint iteration
  joint-5.jpg              Optimized, print-ready joint
  joint-6.jpg              Optimized, print-ready joint
assets/img/stand/
  hero.jpg                 The finished telescoping actuator
  cad-assembly.jpg         Top-level CAD assembly
  cross-section.jpg        Cross section showing the telescoping screw stages
assets/img/pounce/
  hero.jpg                 POUNCE prototype
  prototype.jpg            Current prototype: looks-like housing with the iterated jump
  proof-of-concept.jpg     Hand-cranked proof of concept for the jump
```

## Edit text or add a project
All the words are in `src/content.py`. To add a project, copy one of the project blocks, give it a new `slug` and `name` (the acronym is built from the first letter of each word), then run:

    python3 src/build.py

That rewrites `index.html` and `projects/*.html`. Then add its photos in `assets/img/<slug>/`.

## Before you share it
Search the site for `TODO` and either fill in those numbers or delete the line. They show up as dashed boxes so you can't miss them.

POUNCE links to `pounce/index.html`. Put the POUNCE course portfolio site in a folder called `pounce/` at the repo root and that link will work.

## Resume
Replace `resume/Keith_Biteng_resume.pdf` with the newest version and keep the same file name.

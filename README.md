# CS26 GitHub Workshop

```
  ██████╗███████╗██████╗  ██████╗
 ██╔════╝██╔════╝╚════██╗██╔════╝
 ██║     ███████╗ █████╔╝███████╗
 ██║     ╚════██║██╔═══╝ ██╔═══██╗
 ╚██████╗███████║███████╗╚██████╔╝
  ╚═════╝╚══════╝╚══════╝ ╚═════╝
```

![Python](https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Status](https://img.shields.io/badge/status-live%20demo-orange)

A small terminal animation in Python, built live during the CS26 GitHub workshop. It prints some system info, types out `191 * 7` in large block digits and reveals the answer with fireworks.

The repo is meant as an example of a small project that is easy to understand at a glance: a clear README, one script and no setup.

## Demo

The end of the output, without colors and animation:

```text
  Python    3.13.18
  System    macOS (arm64)
  Run at    2026-12-09 13:36

 ██  █████   ██            ███████
███ ██   ██ ███   ██  ██        ██   ██████
 ██  ██████  ██    ████        ██
 ██      ██  ██   ██  ██      ██     ██████
 ██  █████   ██               ██              ██ ██ ██

 ██╗██████╗ ██████╗ ███████╗
███║╚════██╗╚════██╗╚════██║
╚██║ █████╔╝ █████╔╝    ██╔╝
 ██║ ╚═══██╗ ╚═══██╗   ██╔╝
 ██║██████╔╝██████╔╝   ██║
 ╚═╝╚═════╝ ╚═════╝    ╚═╝
```

## Presentation

The slides from the workshop, "GitHub som portfolio" (in Swedish). They cover why your GitHub matters, what to check before a repo goes public and how to get a free portfolio site with GitHub Pages.

**[Browse the slides online](https://danielhallbro.github.io/CS26-Workshop/)** · [Download the PDF](slides/github-som-portfolio.pdf)

<p>
  <a href="https://danielhallbro.github.io/CS26-Workshop/#1"><img src="slides/thumb/01.png" width="24%" alt="Title slide"></a>
  <a href="https://danielhallbro.github.io/CS26-Workshop/#5"><img src="slides/thumb/05.png" width="24%" alt="What can you put up?"></a>
  <a href="https://danielhallbro.github.io/CS26-Workshop/#7"><img src="slides/thumb/07.png" width="24%" alt="Before you make a repo public"></a>
  <a href="https://danielhallbro.github.io/CS26-Workshop/#9"><img src="slides/thumb/09.png" width="24%" alt="From repo to live site"></a>
</p>

The slide viewer is a single `index.html` in this repo, served by GitHub Pages. It is the same setup the slides walk through.

## Features

- Large block text that stays readable on a projector
- Frame by frame animation in the terminal using ANSI escape codes
- Fireworks with a fixed random seed, so every run looks the same
- Plain output when piped or when `NO_COLOR` is set
- Standard library only, nothing to install

## Getting started

```bash
git clone https://github.com/DanielHallbro/CS26-Workshop.git
cd CS26-Workshop
python3 main.py
```

Requires Python 3.9 or newer. Run it in a terminal window at least 60 characters wide.

## Project structure

```
.
├── main.py                          # the animation
├── index.html                       # slide viewer, served by GitHub Pages
├── slides/
│   ├── github-som-portfolio.pdf     # the presentation
│   ├── img/                         # slides as PNG, 1600 px
│   └── thumb/                       # thumbnails, 480 px
└── README.md                        # you are here
```

## What I learned

How to go from an empty folder to a public repo by writing code, committing it with a clear message and pushing it to GitHub. On the code side, how terminals redraw text in place by moving the cursor with ANSI escape codes.

## Roadmap

- [x] Banner and system info
- [x] Animated reveal
- [x] Slides online with GitHub Pages
- [ ] Add a GIF of the animation to this README

## Author

Built by CS26 at Frans Schartaus Handelsinstitut, Stockholm.

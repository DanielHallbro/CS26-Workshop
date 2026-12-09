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
  Run at    2026-12-03 13:05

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

## Features

- Large block text that stays readable on a projector
- Frame by frame animation in the terminal using ANSI escape codes
- Fireworks with a fixed random seed, so every run looks the same
- Plain output when piped or when `NO_COLOR` is set
- Standard library only, nothing to install

## Getting started

```bash
git clone https://github.com/<username>/<repo>.git
cd <repo>
python3 main.py
```

Requires Python 3.9 or newer. Run it in a terminal window at least 60 characters wide.

## Project structure

```
.
├── main.py     # the animation
└── README.md   # you are here
```

## What I learned

How to go from an empty folder to a public repo by writing code, committing it with a clear message and pushing it to GitHub. On the code side, how terminals redraw text in place by moving the cursor with ANSI escape codes.

## Roadmap

- [x] Banner and system info
- [x] Animated reveal
- [ ] Add a GIF of the animation to this README

## Author

Built by CS26 at Frans Schartaus Handelsinstitut, Stockholm.

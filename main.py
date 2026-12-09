"""Live demo script for the CS26 GitHub workshop."""

import math
import os
import platform
import random
import sys
import time
from datetime import datetime

BANNER = r"""
  ██████╗███████╗██████╗  ██████╗
 ██╔════╝██╔════╝╚════██╗██╔════╝
 ██║     ███████╗ █████╔╝███████╗
 ██║     ╚════██║██╔═══╝ ██╔═══██╗
 ╚██████╗███████║███████╗╚██████╔╝
  ╚═════╝╚══════╝╚══════╝ ╚═════╝
"""

HELLO = r"""
 _   _      _ _                            _     _ _
| | | | ___| | | ___   __      _____  _ __| | __| | |
| |_| |/ _ \ | |/ _ \  \ \ /\ / / _ \| '__| |/ _` | |
|  _  |  __/ | | (_) |  \ V  V / (_) | |  | | (_| |_|
|_| |_|\___|_|_|\___/    \_/\_/ \___/|_|  |_|\__,_(_)
"""

LEET = r"""
 ██╗██████╗ ██████╗ ███████╗
███║╚════██╗╚════██╗╚════██║
╚██║ █████╔╝ █████╔╝    ██╔╝
 ██║ ╚═══██╗ ╚═══██╗   ██╔╝
 ██║██████╔╝██████╔╝   ██║
 ╚═╝╚═════╝ ╚═════╝    ╚═╝
"""

# Solid block digits for the equation, readable from the back of a room
GLYPHS = {
    "1": [" ██ ", "███ ", " ██ ", " ██ ", " ██ "],
    "9": [" █████  ", "██   ██ ", " ██████ ", "     ██ ", " █████  "],
    "7": ["███████ ", "     ██ ", "    ██  ", "   ██   ", "   ██   "],
    "*": ["       ", "██  ██ ", " ████  ", "██  ██ ", "       "],
    "=": ["       ", "██████ ", "       ", "██████ ", "       "],
    ".": ["   ", "   ", "   ", "   ", "██ "],
    " ": ["  "] * 5,
}

GREEN = "\033[32m"
RESET = "\033[0m"
# 256 color codes from cyan to pink, used for the Hello world gradient
GRADIENT = [51, 45, 39, 33, 63, 99, 135, 171, 207]

# Skip colors and animation when output is piped or the user has set NO_COLOR
FANCY = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def green(text: str) -> str:
    return f"{GREEN}{text}{RESET}" if FANCY else text


def gradient(text: str) -> str:
    if not FANCY:
        return text
    width = max(len(line) for line in text.splitlines())
    lines = []
    for line in text.splitlines():
        colored = ""
        for i, char in enumerate(line):
            code = GRADIENT[i * len(GRADIENT) // width]
            colored += f"\033[38;5;{code}m{char}"
        lines.append(colored + RESET)
    return "\n".join(lines)


def system_name() -> str:
    names = {"Darwin": "macOS", "Windows": "Windows", "Linux": "Linux"}
    return f"{names.get(platform.system(), platform.system())} ({platform.machine()})"


def draw(frame: list[str], first: bool) -> None:
    """Redraw the canvas in place by moving the cursor back up."""
    if not first:
        print(f"\033[{len(frame)}A", end="")
    for line in frame:
        print(f"\033[2K{line}{RESET}")


def fireworks(width: int = 60, height: int = 15) -> None:
    rng = random.Random(1337)  # same show every run
    colors = [196, 208, 226, 46, 51, 201]
    bursts = [  # (x, y, start frame, color)
        (12, 4, 0, rng.choice(colors)),
        (46, 3, 5, rng.choice(colors)),
        (30, 5, 10, rng.choice(colors)),
        (20, 9, 15, rng.choice(colors)),
        (42, 10, 18, rng.choice(colors)),
    ]
    leet = LEET.strip("\n").splitlines()
    top = (height - len(leet)) // 2
    left = (width - max(len(line) for line in leet)) // 2
    total = 60

    for f in range(total):
        grid = [[" "] * width for _ in range(height)]
        paint = [[0] * width for _ in range(height)]

        for x, y, start, color in bursts:
            age = f - start
            if age < 0:
                continue
            if age < 4:  # rocket going up
                ry = height - 1 - (height - 1 - y) * age // 4
                grid[ry][x], paint[ry][x] = "|", 250
                continue
            r = age - 4
            if r > 7:
                continue
            char = "*" if r < 3 else "+" if r < 6 else "."
            for a in range(0, 360, 20):
                px = x + round(math.cos(math.radians(a)) * r * 2)
                py = y + round(math.sin(math.radians(a)) * r)
                if 0 <= px < width and 0 <= py < height:
                    grid[py][px], paint[py][px] = char, color

        # 1337 appears once the last rocket has burst, flashing before it settles
        if f >= 24:
            flash = colors[(f // 2) % len(colors)] if f < total - 1 else 46
            for i, line in enumerate(leet):
                for j, char in enumerate(line):
                    if char != " ":
                        grid[top + i][left + j], paint[top + i][left + j] = char, flash

        frame = []
        for row, codes in zip(grid, paint):
            frame.append("".join(
                f"\033[38;5;{c}m{ch}" if c else ch for ch, c in zip(row, codes)
            ))
        draw(frame, first=f == 0)
        time.sleep(0.07)


def big(text: str) -> list[str]:
    rows = [""] * 5
    for char in text:
        rows = [row + part for row, part in zip(rows, GLYPHS[char])]
    return rows


def big_type(text: str, delays: dict[str, float]) -> None:
    """Type text in big letters, one character at a time."""
    for i in range(1, len(text) + 1):
        draw([f"\033[1m{row}" for row in big(text[:i])], first=i == 1)
        time.sleep(delays.get(text[i - 1], 1.0))


def calculate() -> None:
    if not FANCY:
        print("\n".join(big("191 * 7 = ...")) + "\n")
        print(LEET.strip("\n"))
        return
    # One second per digit and sign, no wait on spaces, shorter on the dots
    big_type("191 * 7 = ...", {" ": 0.0, ".": 0.6})
    print()
    time.sleep(0.3)
    fireworks()


def main() -> None:
    print(green(BANNER.strip("\n")))
    print(gradient(HELLO.rstrip()))
    print()
    print(f"  Python    {platform.python_version()}")
    print(f"  System    {system_name()}")
    print(f"  Run at    {datetime.now():%Y-%m-%d %H:%M}")
    print()
    calculate()


if __name__ == "__main__":
    main()

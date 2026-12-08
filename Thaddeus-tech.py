#!/usr/bin/env python3
"""Thaddeus-tech: custom Termux banner with social links."""

import argparse
import datetime
import json
import os
import sys

CONFIG = os.path.expanduser("~/.thaddeus-tech.json")
WIDTH = 40

SOCIALS = [
    ("Threads", "https://www.threads.com/@moffatprepares"),
    ("Instagram", "https://www.instagram.com/moffatprepares"),
    ("Twitter/X", "https://x.com/moffatprepares"),
    ("Facebook", "https://www.facebook.com/havilah.0"),
]

RED, GR, YE, BL, MA, CY = (
    "\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m",
)
RST, BOLD = "\033[0m", "\033[1m"
RAINBOW = [RED, YE, GR, CY, BL, MA]

LINK_COLORS = {
    "Threads": MA,
    "Instagram": RED,
    "Twitter/X": CY,
    "Facebook": BL,
    "WhatsApp": GR,
}


def rainbow(text):
    out, i = "", 0
    for ch in text:
        if ch == " ":
            out += ch
        else:
            out += RAINBOW[i % len(RAINBOW)] + BOLD + ch
            i += 1
    return out + RST


def load():
    try:
        with open(CONFIG) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save(cfg):
    with open(CONFIG, "w") as f:
        json.dump(cfg, f)


def greeting():
    h = datetime.datetime.now().hour
    if h < 12:
        return "Good morning"
    if h < 18:
        return "Good afternoon"
    return "Good evening"


def box(lines):
    print(MA + "╔" + "═" * WIDTH + "╗" + RST)
    for text, color in lines:
        pad = WIDTH - len(text)
        left = pad // 2
        shown = rainbow(text) if color == "rainbow" else color + text + RST
        print(MA + "║" + RST + " " * left + shown
              + " " * (pad - left) + MA + "║" + RST)
    print(MA + "╚" + "═" * WIDTH + "╝" + RST)


def link_line(label, url):
    c = LINK_COLORS.get(label, CY)
    print(f"  {c}{BOLD}{label:<10}{RST} {c}{url}{RST}")


def banner(cfg):
    name = cfg.get("username", "Friend")
    now = datetime.datetime.now().strftime("%a %d %b %Y  %H:%M")
    print()
    box([
        ("", CY),
        ("T H A D D E U S - T E C H", "rainbow"),
        ("", CY),
        (f"{greeting()}, {name}!", YE),
        (now, CY),
        ("", CY),
    ])
    print(f"\n{YE}{BOLD}  Connect with me{RST}")
    for label, url in SOCIALS:
        link_line(label, url)
    number = "".join(c for c in cfg.get("whatsapp", "") if c.isdigit())
    if number:
        link_line("WhatsApp", f"https://wa.me/{number}")
    else:
        print(f"  {GR}{BOLD}{'WhatsApp':<10}{RST} {RED}run: python "
              f"Thaddeus-tech.py --whatsapp 2348012345678{RST}")
    print(f"\n{BL}  Tip: long-press a link to open it.{RST}\n")


def main():
    p = argparse.ArgumentParser(description="Thaddeus-tech Termux banner")
    p.add_argument("--name", help="set the username shown in the banner")
    p.add_argument("--whatsapp", help="WhatsApp number with country code")
    p.add_argument("--reset", action="store_true", help="clear settings")
    args = p.parse_args()

    cfg = load()
    if args.reset:
        if os.path.exists(CONFIG):
            os.remove(CONFIG)
        cfg = {}
    changed = False
    if args.name:
        cfg["username"] = args.name.strip()
        changed = True
    if args.whatsapp:
        cfg["whatsapp"] = args.whatsapp.strip()
        changed = True
    if "username" not in cfg and sys.stdin.isatty():
        entered = input("Enter your username: ").strip()
        cfg["username"] = entered or "Friend"
        changed = True
    if changed:
        save(cfg)
    banner(cfg)


if __name__ == "__main__":
    main()

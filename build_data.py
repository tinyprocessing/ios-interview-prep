#!/usr/bin/env python3
"""Build data.js from parts/ (EN) and parts_ru/ (RU).

    python3 build_data.py           write data.js
    python3 build_data.py --check   exit 1 if data.js differs from the parts

Card order matters: embeddings.json and saved progress refer to cards by
category and position, so edit cards in place and do not reorder them.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# (id, source file, English name, Russian name), in display order.
CATEGORIES = [
    ("memory", "01_memory", "Memory Management & ARC", "Управление памятью и ARC"),
    ("swift", "02_swift", "Swift Language Internals", "Внутреннее устройство Swift"),
    ("concurrency", "03_concurrency", "Concurrency", "Конкурентность"),
    ("uikit", "04_uikit", "UIKit", "UIKit"),
    ("swiftui", "05_swiftui", "SwiftUI", "SwiftUI"),
    ("arch", "06_arch", "Architecture & Design Patterns", "Архитектура и паттерны"),
    ("systemdesign", "07_systemdesign", "System Design (iOS)", "Системный дизайн (iOS)"),
    ("net", "08_net", "Networking & Persistence", "Сеть и хранение данных"),
    ("algos", "09_algos", "Coding / Algorithms (explain-aloud)", "Алгоритмы (объяснить вслух)"),
    ("testing", "10_testing", "Testing, Tooling & Behavioral", "Тестирование, инструменты, behavioral"),
]
FIELDS = ("q", "a", "d", "f")


def load(folder, name):
    cards = json.loads((ROOT / folder / f"{name}.json").read_text(encoding="utf-8"))
    for i, card in enumerate(cards):
        if tuple(card) != FIELDS or not all(isinstance(v, str) and v for v in card.values()):
            sys.exit(f"{folder}/{name}.json, card {i}: expected non-empty fields q, a, d, f in this order")
    return cards


def build():
    data = {}
    for cat_id, name, _, _ in CATEGORIES:
        en, ru = load("parts", name), load("parts_ru", name)
        if len(en) != len(ru):
            sys.exit(f"{name}: {len(en)} EN cards, {len(ru)} RU cards")
        data[cat_id] = [{"en": e, "ru": r} for e, r in zip(en, ru)]
    total = sum(len(cards) for cards in data.values())
    categories = [{"id": c, "en": en, "ru": ru} for c, _, en, ru in CATEGORIES]

    def dump(value):
        return json.dumps(value, ensure_ascii=False, indent=2)

    return (
        f"/* Auto-generated: {total} Senior iOS interview Q&A (EN + RU). Do not edit by hand. */\n"
        f"const CATEGORIES = {dump(categories)};\n\n"
        f"const DATA = {dump(data)};\n"
    ), total


def main():
    text, total = build()
    target = ROOT / "data.js"
    if "--check" in sys.argv[1:]:
        if target.read_bytes() != text.encode("utf-8"):
            sys.exit("data.js is out of date: run python3 build_data.py")
        print(f"data.js is up to date: {total} cards")
    else:
        target.write_bytes(text.encode("utf-8"))
        print(f"data.js written: {total} cards")


if __name__ == "__main__":
    main()

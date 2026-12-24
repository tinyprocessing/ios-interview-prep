# Senior iOS Interview Prep

A static study reference with **300 Senior iOS interview questions & answers**, organized for self-testing and deep understanding — not flashcard memorization.

🔗 **Live site:** https://tinyprocessing.github.io/ios-interview-prep/

Answers are written with the help of AI and only partly checked. Report mistakes in [Issues](https://github.com/tinyprocessing/ios-interview-prep/issues).

## What's inside

Each question has four parts:

- **Model answer** — a natural spoken answer (3–5 sentences) you can say out loud in an interview.
- **Deep dive** — how/why it works under the hood, subtleties, common misconceptions.
- **Follow-up trap** — a Senior-level gotcha question + its short correct answer.

### Categories (300 total)

| Category | Count |
|---|---|
| Memory Management & ARC | 35 |
| Swift Language Internals | 40 |
| Concurrency | 40 |
| UIKit | 30 |
| SwiftUI | 30 |
| Architecture & Design Patterns | 35 |
| System Design (iOS) | 30 |
| Networking & Persistence | 25 |
| Coding / Algorithms (explain-aloud) | 20 |
| Testing, Tooling & Behavioral | 15 |

## Features

- **Bilingual** — English by default, switch to Russian with one click (RU/EN toggle); choice is remembered
- Live, typo-tolerant search across questions and answers
- Cards collapsed by default (self-test mode) — click to reveal the answer
- "Learned" checkboxes with progress tracking per category (saved in `localStorage`)
- "Unlearned only" filter, expand/collapse all
- Dark / light theme toggle
- Optional search by meaning: it starts only when you press the button, which downloads Transformers.js from jsDelivr and an embedding model from Hugging Face, about 140 MB in total
- No backend

## Run locally

Just open `index.html` in a browser — no build step. Search by meaning needs the page served over HTTP, for example with `python3 -m http.server`.

## Tech

Plain HTML / CSS / vanilla JS. Content lives in `parts/` (EN) and `parts_ru/` (RU); after editing it, run `python3 build_data.py` to rebuild `data.js`.

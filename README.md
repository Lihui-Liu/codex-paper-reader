# Codex Paper Reader

This repository provides a reusable Codex skill for reading mathematics and AI/computer science research papers.

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate

install dependencies:

'''bash

pip install -r requirements.txt




Directory layout

papers/math/    Mathematics papers
papers/ai/      AI and computer science papers
outputs/        Extracted PDF text
notes/math/     Mathematics paper notes
notes/ai/       AI/CS paper notes



Skill location

.agents/skills/research-paper-reader/SKILL.md


Manual PDF extraction

For a mathematics paper:
python .agents/skills/research-paper-reader/scripts/extract_pdf_text.py papers/math/example.pdf

For an AI paper:
python .agents/skills/research-paper-reader/scripts/extract_pdf_text.py papers/ai/example.pdf


Usage in Codex

Read a mathematics paper:
Use $research-paper-reader to read papers/math/example.pdf.
Extract the PDF text first.
Then write a structured mathematics paper note in notes/math/example.md.
Focus on main theorems, assumptions, proof strategy, key estimates, and relevance to PDE research.


Read an AI paper:
Use $research-paper-reader to read papers/ai/example.pdf.
Extract the PDF text first.
Then write a structured AI/CS paper note in notes/ai/example.md.
Focus on method, model, training objective, experiments, benchmarks, limitations, and reproducibility.

Read an AI-for-math paper:
Use $research-paper-reader to read papers/ai/example.pdf.
Write a mixed mathematics/AI note.
Separate mathematical claims, empirical claims, and formal verification status.

Notes

PDF extraction may corrupt formulas. Important theorem statements, assumptions, formulas, algorithms, and tables should be manually verified from the original PDF.

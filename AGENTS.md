# AGENTS.md

## Repository purpose

This repository is used for reading, extracting, and analyzing research papers with Codex.

The main use cases are:

1. Mathematics papers, especially analysis, PDE, compressible Navier-Stokes equations, Euler equations, singularity formation, implosion, weak solutions, and related topics.
2. Computer science and AI papers, especially large language models, AI for mathematics, formal theorem proving, Lean, proof assistants, benchmarks, distillation, agents, and model evaluation.

## Repository layout

- `papers/math/`: mathematics PDF papers.
- `papers/ai/`: AI and computer science PDF papers.
- `outputs/`: extracted raw text or intermediate files.
- `notes/math/`: structured notes for mathematics papers.
- `notes/ai/`: structured notes for AI/CS papers.
- `.agents/skills/research-paper-reader/`: reusable Codex skill for reading papers.

## General rules

- Do not invent theorem statements, assumptions, citations, algorithms, experiments, or numerical results.
- If PDF extraction is incomplete, explicitly mark the unclear part.
- Preserve exact parameter ranges, hypotheses, function spaces, and theorem conclusions.
- For mathematics papers, prioritize precision over fluency.
- For AI papers, distinguish clearly between method, experiment, benchmark, ablation, limitation, and claim.
- Always save final notes as Markdown files under `notes/math/` or `notes/ai/`.
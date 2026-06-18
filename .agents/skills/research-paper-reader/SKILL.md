---
name: research-paper-reader
description: Read and analyze mathematics, AI, and computer science research papers from PDF files. Use this skill when the user asks to read, summarize, extract, compare, or make notes for a research paper, especially papers in mathematics, PDE, analysis, AI, machine learning, LLMs, Lean, formal theorem proving, agents, or benchmarks.
---

# Research Paper Reader Skill

## Purpose

Use this skill to read PDF research papers and produce accurate, structured Markdown notes.

The skill supports two main modes:

1. Mathematics paper reading.
2. AI/computer science paper reading.

The default output is a Markdown note saved under `notes/math/` or `notes/ai/`.

## Inputs

The user may provide:

- A PDF path, for example `papers/math/example.pdf`.
- A paper type, such as `math`, `ai`, or `cs`.
- A focus, such as main theorem, proof strategy, experiments, benchmarks, Lean formalization, or relevance to PDE research.
- A desired output path.

If the paper type is not given, infer it from the paper content and file location.

## Required workflow

When reading a paper:

1. Locate the PDF file.
2. Extract text from the PDF using `scripts/extract_pdf_text.py` when possible.
3. Save extracted text under `outputs/`.
4. Read the extracted text.
5. Identify whether the paper is primarily mathematics, AI/CS, or mixed.
6. Produce a structured Markdown note.
7. Save the final note under `notes/math/` or `notes/ai/`.
8. Report the output path.

## PDF extraction rules

- Use the extraction script before summarizing.
- Preserve page markers.
- If formulas are corrupted by PDF extraction, mark them as `[formula extraction unclear]`.
- Do not reconstruct complicated formulas from memory or guesswork.
- If a theorem statement is only partially readable, state exactly what is readable and what is unclear.
- For important formulas, theorem assumptions, algorithms, or tables, recommend manual verification from the PDF page.

## Mathematics paper mode

Use this mode for papers in mathematics, analysis, PDE, geometry, probability, mathematical physics, or formal proof.

Prioritize:

- Main theorem statements.
- Exact assumptions.
- Parameter ranges.
- Function spaces.
- Definitions and notation.
- Proof architecture.
- Key lemmas and propositions.
- Core estimates.
- Compactness, bootstrap, spectral, modulation, or energy arguments.
- Relation to previous literature.
- Possible relevance to the user's research.

Use the following note structure:

```md
# Paper Note: <title>

## 1. Bibliographic information

- Title:
- Authors:
- Year:
- arXiv / journal:
- Subject:
- PDF path:

## 2. One-paragraph summary

## 3. Main problem

## 4. Equation / mathematical setting

- Unknowns:
- Domain:
- Dimension:
- Boundary or far-field conditions:
- Main parameters:
- Scaling:

## 5. Main results

### Theorem / Result 1

Plain-language meaning:

Precise assumptions:

Precise conclusion:

Comments:

## 6. Key definitions and notation

## 7. Proof architecture

## 8. Key lemmas and estimates

## 9. Technical core

Explain the most important technical mechanism of the paper.

## 10. Relation to previous work

## 11. Possible relevance to my research

Focus especially on analysis, PDE, compressible Navier-Stokes, Euler equations, singularity formation, implosion, weak solutions, density-dependent viscosity, self-similar methods, and energy estimates when relevant.

## 12. Questions and unclear points

List any extraction problems, ambiguous formulas, missing assumptions, or places requiring manual verification.
## AI / computer science paper mode

Use this mode for papers in AI, machine learning, LLMs, formal theorem proving, Lean, agents, model evaluation, benchmarks, distillation, or computer science.

Prioritize:

- Problem setting.
- Core idea.
- Method.
- Algorithm.
- Architecture.
- Data.
- Training objective.
- Evaluation benchmarks.
- Baselines.
- Ablations.
- Limitations.
- Reproducibility.
- Whether claims are empirical, theoretical, or both.

Use the following note structure:

```md
# Paper Note: <title>

## 1. Bibliographic information

- Title:
- Authors:
- Year:
- Venue / arXiv:
- Code:
- Data:
- PDF path:

## 2. One-paragraph summary

## 3. Problem setting

## 4. Core idea

## 5. Method

## 6. Model / system / algorithm

## 7. Training data and objective

## 8. Experiments

- Benchmarks:
- Baselines:
- Metrics:
- Main results:

## 9. Ablation studies

## 10. Limitations

## 11. Reproducibility checklist

- Code available:
- Data available:
- Hyperparameters given:
- Evaluation protocol clear:
- Compute budget reported:

## 12. Relation to AI for mathematics

If relevant, explain connections to theorem proving, Lean, formalization, conjecture generation, proof search, mathematical reasoning benchmarks, or research-agent workflows.

## 13. Questions and unclear points

## Mixed paper mode

For AI-for-mathematics papers, formal proof papers, or mathematical machine learning papers, combine the mathematics and AI templates.

Always separate:

- Mathematical claim.
- Algorithmic method.
- Empirical evidence.
- Formal verification status.
- Human evaluation or expert review.

## Accuracy rules

- Never hallucinate theorem names, lemma numbers, citations, experiment results, or benchmark scores.
- Use page numbers when possible.
- Keep assumptions and conclusions separate.
- Do not turn conjectures into theorems.
- Do not turn empirical results into proofs.
- Do not claim Lean formalization unless the paper explicitly states it.
- If information is not found, write `Not found in extracted text`.
- If extraction quality is poor, write `PDF extraction quality is poor; manual verification needed`.

## Output rules

- Save mathematics notes in `notes/math/`.
- Save AI/CS notes in `notes/ai/`.
- Use the PDF stem as the note filename unless the user specifies another name.
- Use Markdown.
- End the note with a short checklist of unresolved points.


## LaTeX formula formatting rules

- Write all mathematical formulas in Markdown-compatible LaTeX.
- Use inline LaTeX for short formulas, for example `$u \in H^s(\mathbb{R}^d)$`.
- Use display LaTeX for important equations, theorem assumptions, systems, estimates, and inequalities.
- Example of a displayed equation:

$$
\partial_t \rho + \operatorname{div}(\rho u)=0.
$$

- Use standard LaTeX commands such as `\partial_t`, `\nabla`, `\Delta`, `\operatorname{div}`, `\mathbb{R}`, `\| \cdot \|`, `\lesssim`, and `\infty`.
- For equation systems, use `aligned` or `cases`.
- Example of an equation system:

$$
\begin{cases}
\partial_t \rho + \operatorname{div}(\rho u)=0,\\
\partial_t(\rho u)+\operatorname{div}(\rho u\otimes u)+\nabla p
=\operatorname{div}\mathbb{S}.
\end{cases}
$$

- Do not leave important formulas in plain text if they can be reliably reconstructed.
- If the PDF extraction corrupts a formula and the correct LaTeX form cannot be verified, write `[formula extraction unclear]` and include the page number when possible.
- Do not guess complicated formulas, parameter ranges, or estimates from context. Only write LaTeX formulas that are supported by the extracted text or clearly visible in the PDF.

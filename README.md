# EEG/BCI Lab Handbook

This repository is a living EEG/BCI learning trail for new lab members. It is not a complete EEG textbook. The goal is to help new students enter the lab's research direction faster through plain-language explanations, minimal mathematics, runnable notebooks, annotated papers, lab-specific research context, and common misunderstandings.

Some sections are starter drafts by design. The structure is meant to be extended as the lab's questions and methods evolve.

## Learning spine

```text
EEG basics
-> signals/arrays/math
-> P300
-> SSVEP
-> hybrid P300+SSVEP speller
-> filtering/epochs/ERP/PSD
-> CCA/TRCA
-> ITR/evaluation
-> BCI literacy
-> calibration/adaptation
-> open thesis questions
```

## Quick start

```bash
uv sync
uv run pytest
uv run jupyter lab
```

The starter notebooks in `notebooks/` are designed to run top-to-bottom after the environment is synced.

## Repository map

- `book/`: beginner-facing conceptual pages
- `math/`: small math notes that support the conceptual pages
- `notebooks/`: executable starter notebooks
- `src/eeg_bci_lab/`: reusable code for signals, metrics, and plotting
- `bibliography/`: annotated reading pipeline starter files
- `lab-lineage/`: prior-thesis context and forward-looking questions
- `figures/`: figure assets and notes
- `datasets/`: dataset guidance only, with no large files checked in
- `tests/`: pytest coverage for reusable code

## Acceptance criteria

- `uv sync` succeeds.
- `uv run pytest` succeeds.
- `uv run jupyter lab` can open the notebooks.
- The starter notebooks run top-to-bottom.


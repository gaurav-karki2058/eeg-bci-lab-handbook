# What Is BCI?

Difficulty: Level 0  
Prerequisites: `book/01_what_is_eeg.md`

## In one sentence

A brain-computer interface turns measured brain activity into a system output such as selection, control, or feedback.

## Beginner intuition

A BCI is a pipeline. Signals are recorded, processed, summarized into features, and mapped to a decision.

## Why EEG/BCI people care

This pipeline framing helps students connect experiments, code, and evaluation rather than seeing them as separate topics.

## Minimal math

At a high level, a classifier turns arrays of numbers into predicted labels.

## Small code intuition

For an SSVEP toy example, a PSD peak near a stimulus frequency can serve as simple evidence for classification.

## Common misunderstandings

- A BCI is not only a classifier; timing, calibration, and feedback matter too.
- A high offline score does not guarantee a good user experience.

## Where this appears later

This page leads into P300, SSVEP, hybrid spellers, and ITR.

## Related notebooks

- `notebooks/02_synthetic_ssvep_fft.ipynb`

## Related papers/resources

- `bibliography/papers.csv`


# Signals As Arrays

Difficulty: Level 0  
Prerequisites: Basic Python indexing

## In one sentence

An EEG recording becomes easier to reason about once you treat it as structured arrays.

## Beginner intuition

One channel is a row of numbers over time. Many channels stacked together become a matrix. Repeated trials add another axis.

## Why EEG/BCI people care

Most beginner bugs come from misunderstanding array shape rather than misunderstanding neuroscience.

## Minimal math

`channels x samples` and `trials x channels x samples` are enough to start.

## Small code intuition

Indexing `data[trial_idx, channel_idx, start:stop]` selects one time window from one channel in one trial.

## Common misunderstandings

- The sample axis is not the same as seconds; you need a sampling rate to convert them.

## Where this appears later

This supports epochs, feature extraction, and batch evaluation.

## Related notebooks

- `notebooks/01_fake_eeg_tensor.ipynb`

## Related papers/resources

- `book/01_what_is_eeg.md`


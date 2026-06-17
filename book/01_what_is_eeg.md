# What Is EEG?

Difficulty: Level 0  
Prerequisites: None

## In one sentence

EEG measures voltage changes at the scalp that reflect coordinated neural activity.

## Beginner intuition

Each EEG channel is a time series. You can think of it as one sensor reporting how a tiny voltage changes over time.

## Why EEG/BCI people care

Many BCIs depend on extracting useful structure from those time series, such as event-related responses or frequency-specific activity.

## Minimal math

An EEG recording can be stored as an array with one axis for channels and one axis for time samples.

## Small code intuition

If you store data in a NumPy array with shape `(8, 1000)`, that might mean 8 channels and 1000 samples.

## Common misunderstandings

- EEG is not a direct readout of thoughts.
- More channels do not automatically guarantee better decoding.

## Where this appears later

This page supports filtering, epochs, PSD estimation, and trial-based BCI tasks.

## Related notebooks

- `notebooks/01_fake_eeg_tensor.ipynb`

## Related papers/resources

- Introductory EEG notes in the lab's future reading list


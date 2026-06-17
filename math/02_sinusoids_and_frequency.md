# Sinusoids And Frequency

Difficulty: Level 1  
Prerequisites: `math/01_signals_as_arrays.md`

## In one sentence

A sinusoid is the simplest repeating signal and a useful bridge to SSVEP intuition.

## Beginner intuition

If a signal repeats 8 times per second, its dominant frequency is 8 Hz.

## Why EEG/BCI people care

SSVEP methods often look for evidence near known stimulation frequencies.

## Minimal math

A sine wave can be described by frequency, amplitude, duration, and phase.

## Small code intuition

Generating a synthetic sine wave and plotting its PSD shows how a frequency peak appears even with noise.

## Common misunderstandings

- Frequency evidence is not the same as perfect classification.

## Where this appears later

This feeds directly into PSD estimation and SSVEP decoding methods.

## Related notebooks

- `notebooks/02_synthetic_ssvep_fft.ipynb`

## Related papers/resources

- `bibliography/papers.csv`


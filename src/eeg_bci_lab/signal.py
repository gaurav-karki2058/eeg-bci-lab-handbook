"""Signal utilities for introductory EEG/BCI notebooks."""

from __future__ import annotations

import numpy as np
from scipy.signal import welch


def make_sine_wave(
    freq: float,
    sfreq: float,
    duration: float,
    amplitude: float = 1.0,
    phase: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Create a sine wave and matching time vector."""
    if sfreq <= 0:
        raise ValueError("sfreq must be positive")
    if duration <= 0:
        raise ValueError("duration must be positive")

    n_samples = int(round(sfreq * duration))
    t = np.arange(n_samples, dtype=float) / sfreq
    x = amplitude * np.sin(2 * np.pi * freq * t + phase)
    return t, x


def add_gaussian_noise(
    x: np.ndarray,
    noise_level: float = 0.5,
    random_state: int | None = None,
) -> np.ndarray:
    """Add zero-mean Gaussian noise to a signal."""
    if noise_level < 0:
        raise ValueError("noise_level must be non-negative")

    rng = np.random.default_rng(random_state)
    noise = rng.normal(loc=0.0, scale=noise_level, size=np.asarray(x).shape)
    return np.asarray(x, dtype=float) + noise


def compute_welch_psd(
    x: np.ndarray,
    sfreq: float,
    nperseg: int | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute a one-dimensional Welch PSD."""
    if sfreq <= 0:
        raise ValueError("sfreq must be positive")

    x = np.asarray(x, dtype=float)
    if x.ndim != 1:
        raise ValueError("x must be one-dimensional")

    freqs, psd = welch(x, fs=sfreq, nperseg=nperseg)
    return freqs, psd


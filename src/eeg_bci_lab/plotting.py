"""Matplotlib-only plotting helpers."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


def plot_time_signal(t, x, title=None):
    """Plot a time-domain signal."""
    fig, ax = plt.subplots()
    ax.plot(np.asarray(t), np.asarray(x))
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude")
    if title:
        ax.set_title(title)
    fig.tight_layout()
    return fig, ax


def plot_psd(freqs, psd, xlim=None, title=None):
    """Plot a power spectral density estimate."""
    fig, ax = plt.subplots()
    ax.plot(np.asarray(freqs), np.asarray(psd))
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("PSD")
    if xlim is not None:
        ax.set_xlim(xlim)
    if title:
        ax.set_title(title)
    fig.tight_layout()
    return fig, ax


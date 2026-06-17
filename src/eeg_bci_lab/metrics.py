"""Metrics used in starter EEG/BCI examples."""

from __future__ import annotations

import math

import numpy as np


def accuracy(y_true, y_pred) -> float:
    """Return the fraction of correct predictions."""
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    if y_true.shape != y_pred.shape:
        raise ValueError("y_true and y_pred must have matching shapes")
    if y_true.size == 0:
        raise ValueError("y_true and y_pred must be non-empty")
    return float(np.mean(y_true == y_pred))


def itr_bits_per_min(
    n_classes: int,
    accuracy_value: float,
    trial_time_sec: float,
) -> float:
    """Compute Wolpaw-style information transfer rate."""
    if n_classes < 2:
        raise ValueError("n_classes must be at least 2")
    if not 0.0 <= accuracy_value <= 1.0:
        raise ValueError("accuracy_value must be within [0, 1]")
    if trial_time_sec <= 0:
        raise ValueError("trial_time_sec must be positive")

    p = accuracy_value
    n = float(n_classes)

    if p == 0.0:
        bits_per_trial = math.log2(n) + math.log2((1 - p) / (n - 1))
    elif p == 1.0:
        bits_per_trial = math.log2(n)
    else:
        bits_per_trial = (
            math.log2(n)
            + p * math.log2(p)
            + (1 - p) * math.log2((1 - p) / (n - 1))
        )

    return max(0.0, bits_per_trial * 60.0 / trial_time_sec)


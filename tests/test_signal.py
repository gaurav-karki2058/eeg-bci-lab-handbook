import numpy as np

from eeg_bci_lab.signal import add_gaussian_noise, compute_welch_psd, make_sine_wave


def test_make_sine_wave_output_length():
    t, x = make_sine_wave(freq=8.0, sfreq=100.0, duration=2.0)
    assert len(t) == 200
    assert len(x) == 200


def test_compute_welch_psd_returns_matching_shapes():
    _, x = make_sine_wave(freq=10.0, sfreq=200.0, duration=2.0)
    freqs, psd = compute_welch_psd(x, sfreq=200.0)
    assert freqs.shape == psd.shape
    assert freqs.ndim == 1


def test_add_gaussian_noise_preserves_shape():
    x = np.zeros(16)
    noisy = add_gaussian_noise(x, noise_level=0.1, random_state=7)
    assert noisy.shape == x.shape


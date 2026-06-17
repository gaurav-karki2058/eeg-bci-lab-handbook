import pytest

from eeg_bci_lab.metrics import accuracy, itr_bits_per_min


def test_accuracy_returns_expected_value():
    value = accuracy([1, 0, 1, 1], [1, 1, 1, 1])
    assert value == pytest.approx(0.75)


def test_itr_valid_input_is_non_negative():
    value = itr_bits_per_min(n_classes=4, accuracy_value=0.8, trial_time_sec=2.0)
    assert value >= 0.0


@pytest.mark.parametrize(
    ("n_classes", "accuracy_value", "trial_time_sec"),
    [
        (1, 0.5, 1.0),
        (4, -0.1, 1.0),
        (4, 1.1, 1.0),
        (4, 0.5, 0.0),
    ],
)
def test_itr_invalid_inputs_raise_useful_errors(n_classes, accuracy_value, trial_time_sec):
    with pytest.raises(ValueError):
        itr_bits_per_min(
            n_classes=n_classes,
            accuracy_value=accuracy_value,
            trial_time_sec=trial_time_sec,
        )


import pytest

from secure_examples.policy import evaluate_record
from secure_examples.validation import to_minor_units


def test_decimal_string_converts_exactly():
    assert to_minor_units("12.34") == 1234


def test_integer_converts_to_minor_units():
    assert to_minor_units(12) == 1200


def test_float_is_rejected():
    with pytest.raises(TypeError):
        to_minor_units(12.34)


def test_boolean_is_not_accepted_as_integer():
    with pytest.raises(TypeError):
        to_minor_units(True)


def test_non_finite_value_is_rejected():
    with pytest.raises(ValueError):
        to_minor_units("NaN")


def test_more_than_two_decimal_places_are_rejected():
    with pytest.raises(ValueError):
        to_minor_units("1.234")


def test_valid_synthetic_record_is_allowed():
    record = {"category": "sample-a", "value": 500}
    policy = {"maximum_value": 1000, "allowed_categories": ["sample-a"]}
    assert evaluate_record(record, policy) == "ALLOW"


def test_unknown_category_is_denied():
    record = {"category": "unknown", "value": 500}
    policy = {"maximum_value": 1000, "allowed_categories": ["sample-a"]}
    assert evaluate_record(record, policy) == "DENY"


def test_value_above_limit_is_denied():
    record = {"category": "sample-a", "value": 1001}
    policy = {"maximum_value": 1000, "allowed_categories": ["sample-a"]}
    assert evaluate_record(record, policy) == "DENY"


def test_malformed_policy_fails_closed():
    record = {"category": "sample-a", "value": 500}
    policy = {"maximum_value": 1000, "allowed_categories": []}
    assert evaluate_record(record, policy) == "DENY"

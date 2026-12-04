import math
from hypothesis import given, strategies as st

from hypothesis import given, strategies as st
from mobile_data_plan import parse_plan, usage_average, payable_bill


@given(st.text() | st.none())
def test_parse_plan_no_crash(s):
    try:
        parse_plan(s)
    except Exception:
        assert False, f"parse_plan crashed with input: {s!r}"


@given(st.text() | st.none())
def test_usage_average_no_crash(s):
    try:
        usage_average(s)
    except Exception:
        assert False, f"usage_average crashed with input: {s!r}"


@given(st.text() | st.none())
def test_payable_bill_no_crash(s):
    try:
        payable_bill(s)
    except Exception:
        assert False, f"payable_bill crashed with input: {s!r}"

@given(st.floats(allow_nan=True, allow_infinity=True))
def test_overage_rejects_non_finite_data(data_gb):
    if not math.isfinite(data_gb):
        with pytest.raises(ValueError):
            overage_charge("basic", data_gb, False, False)
    else:
        result = overage_charge("basic", data_gb, False, False)
        assert math.isfinite(result)

# Fuzz test 1: parse_plan must reject non-finite GB values
@given(st.sampled_from(["nan", "inf", "Infinity"]))
def test_parse_plan_rejects_non_finite_values(value):
    result = parse_plan(f"standard:{value}")
    assert result == ("Invalid", 0.0)


# Fuzz test 2: usage_average must calculate correctly
@given(st.lists(st.integers(min_value=0, max_value=100000), min_size=1))
def test_usage_average_correctness(values):
    csv = ",".join(map(str, values))
    expected = sum(values) // len(values)
    assert usage_average(csv) == expected


# Fuzz test 3: payable_bill must reject non-finite values
@given(st.sampled_from(["nan", "inf", "Infinity"]))
def test_payable_bill_rejects_non_finite_values(value):
    result = payable_bill(f"{value}|0")
    assert result == 0.0

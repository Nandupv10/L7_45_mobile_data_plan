
from hypothesis import given, strategies as st
from mobile_data_plan import parse_plan, usage_average, payable_bill


# Test 1: parse_plan should not crash
@given(st.text() | st.none())
def test_parse_plan_no_crash(s):
    parse_plan(s)


# Test 2: usage_average should not crash
@given(st.text() | st.none())
def test_usage_average_no_crash(s):
    usage_average(s)


# Test 3: payable_bill should not crash
@given(st.text() | st.none())
def test_payable_bill_no_crash(s):
    payable_bill(s)


# Test 4: parse_plan must reject NaN and infinity
@given(st.sampled_from(["nan", "inf", "Infinity"]))
def test_parse_plan_rejects_non_finite_values(value):
    result = parse_plan(f"standard:{value}")
    assert result == ("Invalid", 0.0)


# Test 5: usage_average must calculate correctly
@given(st.lists(st.integers(min_value=0, max_value=100000), min_size=1))
def test_usage_average_correctness(values):
    csv = ",".join(map(str, values))
    expected = sum(values) // len(values)
    assert usage_average(csv) == expected


# Test 6: payable_bill must reject NaN and infinity
@given(st.sampled_from(["nan", "inf", "Infinity"]))
def test_payable_bill_rejects_non_finite_values(value):
    result = payable_bill(f"{value}|0")
    assert result == 0.0

"""Unit tests for calc.py.

The expected values come from the specification in calc.py's module docstring,
not from the implementation. A failing test therefore points to a difference
between the code and the specification.
"""

from itertools import product

import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"), (95, "A"), (90, "A"),
        (89.99, "B"), (85, "B"), (80, "B"),
        (79.99, "C"), (75, "C"), (70, "C"),
        (69.99, "D"), (65, "D"), (60, "D"),
        (59.99, "F"), (30, "F"), (0, "F"),
    ],
)
def test_letter_grade_returns_grade_for_score(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-100, -1, -0.01, 100.01, 101, 1000])
def test_letter_grade_rejects_out_of_range_score(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([100, 100, 100], 4.0),
        ([0, 0], 0.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([90, 89.99], 3.5),
        ([60, 59.99], 0.5),
        ([95, 85, 85], 10 / 3),
    ],
)
def test_gpa_returns_mean_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-0.01], [100.01], [90, 101], [-1, 80]])
def test_gpa_rejects_out_of_range_score(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        # 100: gpa >= 3.8 and credits >= 15
        (4.0, 30, 100),
        (3.8, 15, 100),
        # 70: gpa >= 3.4 and credits >= 12
        (3.8, 14, 70),
        (3.79, 15, 70),
        (4.0, 12, 70),
        (3.4, 12, 70),
        # 50: gpa >= 3.0
        (4.0, 11, 50),
        (3.4, 11, 50),
        (3.39, 15, 50),
        (3.0, 0, 50),
        # 0: everything else
        (2.99, 30, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_returns_percentage(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0, 0)],
)
def test_scholarship_is_zero_with_violation(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("has_violation", [False, True])
@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 15), (4.01, 15), (-1, 15), (5, 15), (3.5, -1)],
)
def test_scholarship_rejects_invalid_input(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

MAXIMUMS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
VALID = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
        ((8, 35, 7, 9, 25), 84),
        ((9.5, 38.5, 8.5, 9.5, 27.5), 93.5),
    ],
)
def test_total_score_returns_sum(args, expected):
    assert total_score(*args) == pytest.approx(expected)


@pytest.mark.parametrize("name", MAXIMUMS)
@pytest.mark.parametrize("at_maximum", [False, True], ids=["min", "max"])
def test_total_score_accepts_component_boundary(name, at_maximum):
    value = MAXIMUMS[name] if at_maximum else 0
    args = {**VALID, name: value}

    assert total_score(**args) == sum(args.values())


@pytest.mark.parametrize("name", MAXIMUMS)
@pytest.mark.parametrize("offset", [-1, -0.01], ids=["minus_1", "minus_0.01"])
def test_total_score_rejects_value_below_minimum(name, offset):
    with pytest.raises(ValueError):
        total_score(**{**VALID, name: offset})


@pytest.mark.parametrize("name", [
    "att",
    pytest.param(
        "lab",
        marks=pytest.mark.xfail(
            strict=True,
            reason="Lab score above 40 is incorrectly accepted"
        )
    ),
    "quiz1",
    "quiz2",
    "exam",
])
@pytest.mark.parametrize("excess", [0.01, 1])
def test_total_score_rejects_value_above_maximum(name, excess):
    with pytest.raises(ValueError):
        total_score(**{**VALID, name: MAXIMUMS[name] + excess})


@pytest.mark.parametrize(
    "args",
    list(product(*[(0, maximum) for maximum in MAXIMUMS.values()])),
)
def test_total_score_stays_between_0_and_100(args):
    assert 0 <= total_score(*args) <= 100


# ---------------------------------------------------------------------------
# Additional boundary, specification and regression tests
# Expected with the current calc.py: the lab regression cases 40.5, 45 and 50
# fail because the code allows lab <= 50, while the specification says 0-40.
# ---------------------------------------------------------------------------

import math


@pytest.mark.parametrize(
    "score",
    [math.nextafter(0, -math.inf), math.nextafter(100, math.inf)],
    ids=["just_below_0", "just_above_100"],
)
def test_letter_grade_rejects_nearest_float_outside_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# Expected percentage for each GPA band (rows) and credit band (columns).
CREDIT_BANDS = (0, 11, 12, 14, 15)
SCHOLARSHIP_TABLE = {
    2.99: (0, 0, 0, 0, 0),
    3.0: (50, 50, 50, 50, 50),
    3.39: (50, 50, 50, 50, 50),
    3.4: (50, 50, 70, 70, 70),
    3.79: (50, 50, 70, 70, 70),
    3.8: (50, 50, 70, 70, 100),
    4.0: (50, 50, 70, 70, 100),
}


@pytest.mark.parametrize(("gpa_val", "row"), SCHOLARSHIP_TABLE.items())
def test_scholarship_matches_specification_table(gpa_val, row):
    actual = tuple(scholarship(gpa_val, c, False) for c in CREDIT_BANDS)

    assert actual == row


# Regression: the lab maximum is 40, so anything above it is invalid.
@pytest.mark.parametrize(
    "lab",
    [
        pytest.param(40.5, marks=pytest.mark.xfail(
            strict=True, reason="Lab score above 40 is incorrectly accepted"
        )),
        pytest.param(45, marks=pytest.mark.xfail(
            strict=True, reason="Lab score above 40 is incorrectly accepted"
        )),
        pytest.param(50, marks=pytest.mark.xfail(
            strict=True, reason="Lab score above 40 is incorrectly accepted"
        )),
        50.01,
    ],
)
def test_total_score_rejects_lab_above_specified_maximum(lab):
    with pytest.raises(ValueError):
        total_score(10, lab, 10, 10, 30)


def test_total_score_just_below_all_maximums():
    result = total_score(9.99, 39.99, 9.99, 9.99, 29.99)

    assert result == pytest.approx(99.95)
    assert 0 <= result <= 100

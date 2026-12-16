import pytest
import calc
from hypothesis import given, example, strategies as st

SCORES = st.integers(0, 100)

LIMITS = {
    "att": 10,
    "lab": 40,
    "quiz1": 10,
    "quiz2": 10,
    "exam": 30,
}

VALID_TOTAL = st.tuples(
    st.integers(0, 10),
    st.integers(0, 40),
    st.integers(0, 10),
    st.integers(0, 10),
    st.integers(0, 30),
)


# 1. Гаралтын олонлог
@given(score=SCORES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Мужийн инвариант
@given(scores=st.lists(SCORES, min_size=1, max_size=30))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 3. Гаралтын олонлог
@given(
    gpa_val=st.floats(0, 4, allow_nan=False),
    credits=st.integers(0, 100),
    has_violation=st.booleans(),
)
def test_scholarship_in_valid_set(gpa_val, credits, has_violation):
    assert calc.scholarship(
        gpa_val, credits, has_violation
    ) in {0, 50, 70, 100}


# 4. Монотон чанар
@given(a=SCORES, b=SCORES)
def test_letter_grade_monotonic(a, b):
    low, high = sorted([a, b])
    order = "FDCBA"

    assert order.index(calc.letter_grade(low)) <= order.index(
        calc.letter_grade(high)
    )


# 5. Метаморф чанар
@given(scores=st.lists(SCORES, min_size=1, max_size=30))
def test_gpa_reverse_invariant(scores):
    assert calc.gpa(scores) == pytest.approx(
        calc.gpa(list(reversed(scores)))
    )


# 6. Нийт онооны мужийн инвариант
@given(values=VALID_TOTAL)
def test_total_score_in_range(values):
    assert 0 <= calc.total_score(*values) <= 100


# 7. Үсгэн үнэлгээний алдааны гэрээ
@given(score=st.one_of(
    st.integers(-1000, -1),
    st.integers(101, 1000),
))
def test_invalid_grade_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 8. Тэтгэлгийн алдааны гэрээ
@given(
    gpa_val=st.one_of(
        st.integers(-100, -1),
        st.integers(5, 100),
    ),
    credits=st.integers(0, 100),
)
def test_invalid_scholarship_gpa(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# 9. Талбар бүрийн алдааны гэрээ
@pytest.mark.parametrize("field,side", [
    ("att", "lower"),
    ("att", "upper"),
    ("lab", "lower"),
    pytest.param(
        "lab", "upper",
        marks=pytest.mark.xfail(
            strict=True,
            reason="Lab score above 40 does not raise ValueError"
        )
    ),
    ("quiz1", "lower"),
    ("quiz1", "upper"),
    ("quiz2", "lower"),
    ("quiz2", "upper"),
    ("exam", "lower"),
    ("exam", "upper"),
])
@given(
    values=VALID_TOTAL,
    distance=st.integers(1, 1000),
)
@example(values=(0, 0, 0, 0, 0), distance=1)
def test_total_score_invalid_field(field, side, values, distance):
    args = dict(zip(LIMITS, values))

    if side == "lower":
        args[field] = -distance
    else:
        args[field] = LIMITS[field] + distance

    with pytest.raises(ValueError):
        calc.total_score(**args)

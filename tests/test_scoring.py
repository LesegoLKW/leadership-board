from scoring import (
    calculate_quiz_points,
    calculate_exam_points,
)


def test_quiz_pass():
    assert calculate_quiz_points(5, 10) == 3


def test_quiz_fail():
    assert calculate_quiz_points(4, 10) == 1


def test_quiz_zero_questions():
    assert calculate_quiz_points(5, 0) == 0


def test_quiz_exactly_50_percent_passes():
    assert calculate_quiz_points(50, 100) == 3


def test_exam_pass():
    assert calculate_exam_points(50, 100) == 6


def test_exam_fail():
    assert calculate_exam_points(49, 100) == 2


def test_exam_zero_marks():
    assert calculate_exam_points(0, 100) == 2


def test_exam_zero_total_marks():
    assert calculate_exam_points(50, 0) == 0

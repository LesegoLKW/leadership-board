EXAM_PASS_POINTS = 6
EXAM_FAIL_POINTS = 2

QUIZ_PASS_POINTS = 3
QUIZ_FAIL_POINTS = 1

PASS_PERCENTAGE = 50.0


def calculate_quiz_points(score: float, total_questions: int) -> int:
    if total_questions <= 0:
        return 0

    percentage = (score / total_questions) * 100

    if percentage >= PASS_PERCENTAGE:
        return QUIZ_PASS_POINTS

    return QUIZ_FAIL_POINTS


def calculate_exam_points(
    marks_earned: float,
    total_marks: float
) -> int:
    if total_marks <= 0:
        return 0

    percentage = (marks_earned / total_marks) * 100

    if percentage >= PASS_PERCENTAGE:
        return EXAM_PASS_POINTS

    return EXAM_FAIL_POINTS
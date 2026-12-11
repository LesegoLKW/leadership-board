from unittest.mock import patch

from leaderboard import calculate_quiz_leaderboard


def test_quiz_leaderboard_uses_best_attempt():
    results = [
        {
            "student_id": 1,
            "quiz_id": 101,
            "score": 4,
            "total_questions": 10,
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 10,
            "grade": 12,
        },
        {
            "student_id": 1,
            "quiz_id": 101,
            "score": 8,
            "total_questions": 10,
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 10,
            "grade": 12,
        },
    ]

    with patch("leaderboard.get_quiz_results", return_value=results):
        leaderboard = calculate_quiz_leaderboard()

    assert len(leaderboard) == 1
    assert leaderboard[0]["student_id"] == 1
    assert leaderboard[0]["quiz_points"] == 3
    assert leaderboard[0]["quizzes_completed"] == 1


def test_quiz_leaderboard_multiple_students():
    results = [
        {
            "student_id": 1,
            "quiz_id": 101,
            "score": 9,
            "total_questions": 10,
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 10,
            "grade": 12,
        },
        {
            "student_id": 2,
            "quiz_id": 102,
            "score": 4,
            "total_questions": 10,
            "first_name": "Jane",
            "last_name": "Smith",
            "school_id": 20,
            "grade": 11,
        },
    ]

    with patch("leaderboard.get_quiz_results", return_value=results):
        leaderboard = calculate_quiz_leaderboard()

    assert len(leaderboard) == 2

    assert leaderboard[0]["student_id"] == 1
    assert leaderboard[0]["quiz_points"] == 3

    assert leaderboard[1]["student_id"] == 2
    assert leaderboard[1]["quiz_points"] == 1


def test_invalid_quiz_results_are_ignored():
    results = [
        {
            "student_id": 1,
            "quiz_id": 101,
            "score": 5,
            "total_questions": 0,
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 10,
            "grade": 12,
        }
    ]

    with patch("leaderboard.get_quiz_results", return_value=results):
        leaderboard = calculate_quiz_leaderboard()

    assert leaderboard == []


def test_multiple_quizzes_are_counted():
    results = [
        {
            "student_id": 1,
            "quiz_id": 101,
            "score": 8,
            "total_questions": 10,
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 10,
            "grade": 12,
        },
        {
            "student_id": 1,
            "quiz_id": 102,
            "score": 3,
            "total_questions": 10,
            "first_name": "John",
            "last_name": "Doe",
            "school_id": 10,
            "grade": 12,
        },
    ]

    with patch("leaderboard.get_quiz_results", return_value=results):
        leaderboard = calculate_quiz_leaderboard()

    assert len(leaderboard) == 1
    assert leaderboard[0]["student_id"] == 1
    assert leaderboard[0]["quiz_points"] == 4
    assert leaderboard[0]["quizzes_completed"] == 2

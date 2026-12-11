from fastapi import APIRouter

from leaderboard import calculate_quiz_leaderboard


router = APIRouter(prefix="/api")


@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "leadership-board"
    }


@router.get("/leadership-board/quiz")
def quiz_leaderboard():
    leaderboard = calculate_quiz_leaderboard()

    ranked_leaderboard = []

    for rank, student in enumerate(leaderboard, start=1):
        ranked_leaderboard.append({
            "rank": rank,
            "student_id": student["student_id"],
            "student_name": (
                f'{student["first_name"]} {student["last_name"]}'
            ),
            "school_id": student["school_id"],
            "grade": student["grade"],
            "quiz_points": student["quiz_points"],
            "quizzes_completed": student["quizzes_completed"]
        })

    return {
        "success": True,
        "type": "quiz",
        "rules": {
            "pass_percentage": 50,
            "pass_points": 3,
            "fail_points": 1
        },
        "leaderboard": ranked_leaderboard
    }
"""Learner progress tracking module."""

PROGRESS_DATA = {
    1: {"modules_completed": 12, "current_streak_days": 5, "last_active": "2026-11-01"},
    2: {"modules_completed": 8, "current_streak_days": 2, "last_active": "2026-11-02"},
    3: {"modules_completed": 20, "current_streak_days": 14, "last_active": "2026-11-03"},
}

def calculate_completion_percentage(completed: int, total: int = 24) -> float:
    """Calculate the module completion percentage."""
    if total <= 0:
        return 0.0
    return round((completed / total) * 100, 2)

def get_learner_progress(learner_id: int) -> dict:
    """Fetch progress details for a specific learner."""
    data = PROGRESS_DATA.get(learner_id)
    if not data:
        return {"modules_completed": 0, "completion_pct": 0.0, "status": "not_started"}
    
    pct = calculate_completion_percentage(data["modules_completed"])
    return {
        "learner_id": learner_id,
        "modules_completed": data["modules_completed"],
        "completion_percentage": pct,
        "streak_days": data["current_streak_days"],
        "last_active": data["last_active"]
    }

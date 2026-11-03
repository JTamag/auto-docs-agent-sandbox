"""Courses catalog module with TTL in-memory caching."""
import time

COURSES_DB = [
    {"id": "CS101", "title": "Intro to Computer Science", "credits": 3},
    {"id": "MATH201", "title": "Applied Linear Algebra", "credits": 4},
    {"id": "ENG105", "title": "Technical Writing & Communication", "credits": 2},
]

_CACHE = {"timestamp": 0, "data": []}
CACHE_TTL_SECONDS = 300  # 5 minutes

def get_courses(force_refresh: bool = False) -> list[dict]:
    """Retrieve courses catalog with local TTL caching."""
    now = time.time()
    if not force_refresh and _CACHE["data"] and (now - _CACHE["timestamp"] < CACHE_TTL_SECONDS):
        return _CACHE["data"]

    # Simulating DB fetch
    _CACHE["data"] = list(COURSES_DB)
    _CACHE["timestamp"] = now
    return _CACHE["data"]

from fastapi import Header, HTTPException

def verify_token(authorization: str = Header(...)) -> str:
    """Simple token authentication check."""
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    token = authorization.strip()
    if token.lower() != "bearer mock-valid-token":
        raise HTTPException(status_code=403, detail="Invalid token")
    return "authorized_user"

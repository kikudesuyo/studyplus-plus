import sqlite3

from fastapi import HTTPException, status

from api.service.register_user import register_user


def handle_register_user(user_id: str, username: str):
    """ユーザーを登録する"""
    try:
        register_user(user_id, username)
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="User already registered."
        )
    return {
        "message": "User registered successfully",
        "user_id": user_id,
        "username": username,
    }

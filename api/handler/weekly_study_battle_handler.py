from datetime import datetime, timedelta

import pytz
from fastapi import HTTPException, status

from api.handler.session import login_as_bot
from api.service.weekly_study_battle.complete_weekly_study_battle import (
    complete_weekly_study_battle,
)
from api.service.weekly_study_battle.get_weekly_study_battle_status import (
    get_weekly_study_battle_status,
)


def current_battle_start(now: datetime) -> datetime:
    """now が属する週の開始時刻(日本時間の月曜 4:00)を UTC で返す"""
    # 4 時間ずらすと、月曜 4:00 より前は前の週に数えられる
    shifted = now.astimezone(pytz.timezone("Asia/Tokyo")) - timedelta(hours=4)
    monday = shifted - timedelta(days=shifted.weekday())
    start_jst = monday.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(
        hours=4
    )
    return start_jst.astimezone(pytz.utc)


def handle_get_weekly_study_battle_status():
    """現在の週間学習バトルの進捗を取得する"""
    now = datetime.now(pytz.utc)
    start_utc = current_battle_start(now)
    return get_weekly_study_battle_status(start_utc, now, login_as_bot().access_token)


def handle_complete_weekly_study_battle():
    """週間学習バトルを完了する
    日本時間で月曜日の4:00~23:59の間にのみ呼び出せる
    """
    jst = pytz.timezone("Asia/Tokyo")
    now = datetime.now(jst)
    is_monday = now.weekday() == 0
    if not is_monday:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This endpoint can only be called on Mondays.",
        )

    monday_4am_jst = now.replace(hour=4, minute=0, second=0, microsecond=0)
    if now < monday_4am_jst:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This endpoint can only be called after 4 AM JST on Monday.",
        )

    end_utc = monday_4am_jst.astimezone(pytz.utc)
    start_utc = end_utc - timedelta(days=6, hours=23, minutes=59, seconds=59)
    complete_weekly_study_battle(start_utc, end_utc, login_as_bot().access_token)
    return {
        "message": "Weekly study battle registered successfully",
        "end_datetime": end_utc.isoformat(),
    }

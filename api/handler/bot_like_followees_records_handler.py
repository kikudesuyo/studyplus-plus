from api.handler.session import login_as_bot
from api.service.like_record import like_followees_timeline_records_occasionally


def handle_like_followees_records_by_bot():
    """
    フォロー中のユーザーの学習記録にいいねをするハンドラー

    """
    res = login_as_bot()
    like_followees_timeline_records_occasionally(
        res.access_token, res.studyplus_user_id
    )
    return {
        "message": "Followees' timeline records liked successfully",
    }

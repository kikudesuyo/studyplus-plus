from api.handler.session import login_as_bot
from api.service.like_record import like_followees_timeline_records


def handle_like_followees_records():
    """
    フォロー中のユーザーの学習記録にいいねをするハンドラー

    Args:
        access_token: アクセストークン
    """
    res = login_as_bot()
    like_followees_timeline_records(res.access_token, res.studyplus_user_id)
    return {
        "message": "Followees' timeline records liked successfully",
    }

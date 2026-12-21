from api.model.auth_model import AuthModel
from api.service.auth import auth
from api.utils.env_utils import get_required_env_var


def login_as_bot() -> AuthModel:
    """環境変数の資格情報でログインする"""
    return auth(
        consumer_key=get_required_env_var("CONSUMER_KEY"),
        consumer_secret=get_required_env_var("CONSUMER_SECRET"),
        email=get_required_env_var("STUDYPLUS_EMAIL"),
        pasword=get_required_env_var("STUDYPLUS_PASSWORD"),
    )

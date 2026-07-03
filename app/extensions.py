from .repositories.user_repo import UserStore
from .repositories.user_repo import UserFileStore
from .config import Config

def init_db() -> UserStore:
    return UserFileStore(Config.DB_PATH)

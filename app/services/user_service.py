from app.models.user import User
from app.repository.user_repository import UserRepository


class UserService:

    @staticmethod
    def get_profile(user: User) -> User:
        return user

from flask_jwt_extended import create_access_token
from passlib.context import CryptContext

from app.models.user import User
from app.repository.user_repository import UserRepository
from app.repository.refresh_token_repository import RefreshTokenRepository
from app.services.token_service import TokenService
from app.schemas.user_schema import UserCreateSchema, UserLoginSchema
from app.utils.exceptions import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
    UserInactiveError,
)

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


class AuthService:

    @staticmethod
    def register(data: UserCreateSchema) -> User:
        existing_user = UserRepository.get_by_email(data.email)
        if existing_user:
            raise UserAlreadyExistsError("Email already registered")

        password_hash = pwd_context.hash(data.password)

        user = User(
            email=data.email,
            password_hash=password_hash,
        )

        return UserRepository.create(user)

    @staticmethod
    def login(data: UserLoginSchema) -> tuple[str, str]:
        user = UserRepository.get_by_email(data.email)

        # if not user:
        #     raise InvalidCredentialsError("Invalid email or password")

        if not user or not pwd_context.verify(data.password, user.password_hash):
            raise InvalidCredentialsError("Invalid email or password")

        if not user.is_active:
            raise UserInactiveError("User account is inactive")

        # access_token = create_access_token(
        #     identity=str(user.id)
        # )

        access_token, refresh_token = TokenService.generate_tokens(user.id)

        return access_token, refresh_token

    @staticmethod
    def logout(refresh_token: str) -> None:
        RefreshTokenRepository.revoke_by_token(refresh_token)
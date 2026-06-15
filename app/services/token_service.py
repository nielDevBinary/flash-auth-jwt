from datetime import datetime
from flask_jwt_extended import create_access_token, create_refresh_token, decode_token
from app.models.refresh_token import RefreshToken
from app.repository.refresh_token_repository import RefreshTokenRepository
from app.utils.exceptions import InvalidCredentialsError

class TokenService:

    @staticmethod
    def generate_tokens(user_id: id) -> tuple[str, str]:
        identity = str(user_id)  # 🔑 CLAVE

        access_token = create_access_token(identity=identity)
        refresh_token = create_refresh_token(identity=identity)

        decoded = decode_token(refresh_token)
        
        refresh = RefreshToken(
            user_id=user_id,
            token=refresh_token,
            expires_at=datetime.fromtimestamp(decoded["exp"])
        )

        RefreshTokenRepository.create(refresh)
        return access_token, refresh_token
    
    @staticmethod
    def refresh_access_token(refresh_token: str) -> str:
        stored = RefreshTokenRepository.get_by_token(refresh_token)

        if not stored or stored.is_revoked or stored.expires_at < datetime.utcnow():
            raise InvalidCredentialsError("Invalid or expired refresh token")
        return create_access_token(identity=str(stored.user_id))
    
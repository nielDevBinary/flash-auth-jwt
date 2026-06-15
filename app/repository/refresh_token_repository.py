from datetime import datetime
from typing import Optional
from app.extensions import db
from app.models.refresh_token import RefreshToken


class RefreshTokenRepository:

    @staticmethod
    def create(token: RefreshToken) -> RefreshToken:
        db.session.add(token)
        db.session.commit()
        return token
    
    @staticmethod
    def get_by_token(token_str: str) -> Optional[RefreshToken]:
        return RefreshToken.query.filter_by(token=token_str).first()
    
    @staticmethod
    def revoke(token: RefreshToken) -> None:
        token.is_revoked = True
        db.session.commit()

    @staticmethod
    def delete_expired() -> None:
        RefreshToken.query.filter(RefreshToken.expires_at < datetime.utcnow()).delete()
        db.session.commit()
    
    @staticmethod
    def revoke_by_token(token_str: str) -> None:
        token = RefreshToken.query.filter_by(token=token_str).first()

        if token:
            token.is_revoked = True
            db.session.commit()
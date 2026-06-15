from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity

from app.repository.user_repository import UserRepository
from app.utils.exceptions import UserInactiveError, InvalidCredentialsError


def jwt_required_user(fn):
    """
    Decorador personalizado:
    - Verifica JWT
    - Obtiene usuario actual
    - Verifica que esté activo
    - Inyecta user al endpoint
    """

    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()

        user_id = get_jwt_identity()
        user = UserRepository.get_by_id(user_id)

        if not user:
            raise InvalidCredentialsError("Invalid token")

        if not user.is_active:
            raise UserInactiveError("User account is inactive")

        return fn(user, *args, **kwargs)

    return wrapper

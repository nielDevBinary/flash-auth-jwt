from flask import Blueprint, jsonify

from app.schemas.user_schema import UserResponseSchema
from app.services.user_service import UserService
from app.utils.decorators import jwt_required_user

user_bp = Blueprint("users", __name__)


@user_bp.route("/me", methods=["GET"])
@jwt_required_user
def me(user):
    user = UserService.get_profile(user)
    response = UserResponseSchema.model_validate(user)

    return jsonify(response.model_dump())

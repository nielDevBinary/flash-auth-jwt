from flask import Blueprint, request, jsonify

from app.schemas.user_schema import UserCreateSchema, UserLoginSchema
from app.services.auth_service import AuthService

from app.services.token_service import TokenService

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = UserCreateSchema.model_validate(request.json)
    user = AuthService.register(data)

    return jsonify({
        "id": user.id,
        "email": user.email
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = UserLoginSchema.model_validate(request.json)
    # access_token = AuthService.login(data)
    access_token, refresh_token = AuthService.login(data)

    response = jsonify({
        "access_token": access_token
    })    

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False,
        samesite="Lax",
        path="/"
    )

    return response

    # return jsonify({
    #     "access_token": access_token,
    #     "refresh_token": refresh_token
    # }, 200)

@auth_bp.route("/refresh", methods=["POST"])
def refresh():
    print("COOKIES:", request.cookies)
    refresh_token = request.cookies.get("refresh_token")

    if not refresh_token:
        return jsonify({"error": "Refresh token missing"}), 401

    access_token = TokenService.refresh_access_token(refresh_token)
    return jsonify({"access_token": access_token})
 
@auth_bp.route("/logout", methods=["POST"])
def logout():
    refresh_token = request.cookies.get("refresh_token")

    if refresh_token:
        AuthService.logout(refresh_token)
    
    response = jsonify({"message": "Logged out successfully"})
    response.delete_cookie("refresh_token", path="/")

    return response
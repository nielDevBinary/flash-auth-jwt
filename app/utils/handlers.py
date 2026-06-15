from flask import jsonify

from app.utils.exceptions import AppException


def register_error_handlers(app):

    @app.errorhandler(AppException)
    def handle_app_exception(error: AppException):
        response = {
            "error": error.message
        }
        return jsonify(response), error.status_code

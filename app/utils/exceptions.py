class AppException(Exception):
    status_code = 400
    message = "Application error"

    def __init__(self, message=None):
        if message:
            self.message = message
        super().__init__(self.message)


class UserAlreadyExistsError(AppException):
    status_code = 409


class InvalidCredentialsError(AppException):
    status_code = 401


class UserInactiveError(AppException):
    status_code = 403

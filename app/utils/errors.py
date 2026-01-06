class AppError(Exception):
    """Base class for domain-level application errors."""

    pass


class NotFoundError(AppError):
    """Raised when a requested resource cannot be located."""

    pass


class ValidationError(AppError):
    """Raised when input fails business-level validation."""

    pass



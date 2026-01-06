from typing import Final

MAX_FILE_SIZE_BYTES: Final[int] = 5 * 1024 * 1024  # 5 MB
ALLOWED_CONTENT_TYPES: Final[set[str]] = {
    "image/jpeg",
    "image/png",
}


def validate_image(*, filename: str, content_type: str | None, data: bytes) -> None:
    """
    Validate uploaded image semantics:
    - content type must be one of the allowed types,
    - size must not exceed MAX_FILE_SIZE_BYTES.

    Raises ValueError on invalid input.
    """
    if not content_type or content_type not in ALLOWED_CONTENT_TYPES:
        raise ValueError("Invalid file type. Only JPEG and PNG are supported.")

    if not data:
        raise ValueError("Uploaded file is empty.")

    if len(data) > MAX_FILE_SIZE_BYTES:
        raise ValueError("File too large. Maximum allowed size is 5MB.")



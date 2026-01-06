import os
import uuid
from typing import Final

from fastapi import HTTPException, status  # pyright: ignore[reportMissingImports]

STORAGE_DIR: Final[str] = os.path.join(os.path.dirname(__file__), "..", "storage", "images")


def _ensure_storage_dir() -> None:
    os.makedirs(STORAGE_DIR, exist_ok=True)


def save_image(filename: str, content_type: str, data: bytes) -> str:
    """
    Persist the uploaded image to the local file system.

    A UUID-based image_id is generated and used as the file name (with extension).
    """
    _ensure_storage_dir()

    _, ext = os.path.splitext(filename)
    if not ext:
        # Fallback to generic png if extension is missing
        ext = ".png"

    image_id = uuid.uuid4().hex
    stored_filename = f"{image_id}{ext.lower()}"
    path = os.path.join(STORAGE_DIR, stored_filename)

    try:
        with open(path, "wb") as f:
            f.write(data)
    except OSError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to store image",
        ) from exc

    return image_id


def _image_path_from_id(image_id: str) -> str | None:
    """
    Resolve an image_id to an on-disk path, if it exists.

    Since we don't persist metadata, we search for any file starting
    with the image_id in the storage directory.
    """
    _ensure_storage_dir()
    if not image_id:
        return None

    # Look for a file that matches image_id with any extension
    for name in os.listdir(STORAGE_DIR):
        if name.startswith(image_id):
            return os.path.join(STORAGE_DIR, name)
    return None


def image_exists(image_id: str) -> bool:
    return _image_path_from_id(image_id) is not None


def get_image_path(image_id: str) -> str:
    path = _image_path_from_id(image_id)
    if path is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )
    return path



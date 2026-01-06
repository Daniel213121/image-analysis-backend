from fastapi import APIRouter, UploadFile, File, HTTPException, status  # pyright: ignore[reportMissingImports]

from app.services.image_service import save_image
from app.utils.validators import validate_image

router = APIRouter()


@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    """
    Upload an image, validate it, and store it locally.
    Returns a generated image_id for later analysis.
    """
    # Read file content into memory for validation and saving
    content = await file.read()

    try:
        validate_image(filename=file.filename, content_type=file.content_type, data=content)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    image_id = save_image(
        filename=file.filename,
        content_type=file.content_type or "",
        data=content,
    )

    return {"image_id": image_id}



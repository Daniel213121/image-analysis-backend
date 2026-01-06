from fastapi import APIRouter, HTTPException, status  # pyright: ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]

from app.services.analysis_service import analyze_image
from app.services.image_service import image_exists

router = APIRouter()


class AnalyzeRequest(BaseModel):
    image_id: str


@router.post("/analyze")
def analyze(request: AnalyzeRequest):
    """
    Perform a mocked analysis on a previously uploaded image.
    """
    if not request.image_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="image_id is required",
        )

    if not image_exists(request.image_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )

    result = analyze_image(request.image_id)
    return result



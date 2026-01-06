import os
import random
from typing import Final

from app.services.image_service import get_image_path

SKIN_TYPES: Final[list[str]] = ["Dry", "Oily", "Combination", "Normal", "Sensitive"]
ISSUES: Final[list[str]] = [
    "Acne",
    "Hyperpigmentation",
    "Fine lines",
    "Wrinkles",
    "Redness",
    "Dark spots",
]


def analyze_image(image_id: str) -> dict:
    """
    Perform a mocked analysis of the image.

    The logic is intentionally simple and non-AI:
    - ensures the image exists,
    - returns a random skin type and a random subset of issues,
    - generates a pseudo-random confidence score between 0.70 and 0.95.
    """
    # Ensure the image exists; will raise if not found
    path = get_image_path(image_id)

    # Optionally use file size as part of randomness seed to make results
    # stable-ish per file while still being obviously mock.
    try:
        size = os.path.getsize(path)
    except OSError:
        size = random.randint(1, 1_000_000)

    rnd = random.Random()
    rnd.seed(f"{image_id}-{size}")

    skin_type = rnd.choice(SKIN_TYPES)

    # Pick 0–3 random issues
    num_issues = rnd.randint(0, 3)
    issues = rnd.sample(ISSUES, k=num_issues) if num_issues > 0 else []

    confidence = rnd.uniform(0.70, 0.95)

    return {
        "image_id": image_id,
        "skin_type": skin_type,
        "issues": issues,
        "confidence": round(confidence, 2),
    }



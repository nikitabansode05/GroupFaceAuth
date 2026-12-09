
from pathlib import Path

import cv2
import numpy as np


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "models"

DETECTION_MODEL = MODEL_DIR / "face_detection_yunet_2023mar.onnx"


def detect_single_face(image_bytes: bytes):

    if not DETECTION_MODEL.exists():
        raise RuntimeError(
            f"YuNet model not found: {DETECTION_MODEL}"
        )

    # Convert uploaded image bytes into an OpenCV image
    image_array = np.frombuffer(image_bytes, np.uint8)

    image = cv2.imdecode(
        image_array,
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError("Invalid or corrupted image")

    height, width = image.shape[:2]

    if width < 100 or height < 100:
        raise ValueError("Image resolution is too small")

    # Initialize YuNet face detector
    detector = cv2.FaceDetectorYN.create(
        str(DETECTION_MODEL),
        "",
        (width, height),
        0.9,
        0.3,
        5000
    )

    # Detect faces
    _, faces = detector.detect(image)

    if faces is None or len(faces) == 0:
        raise ValueError("No face detected in photograph")

    if len(faces) > 1:
        raise ValueError(
            "Multiple faces detected. Upload an individual photograph."
        )

    return image, faces[0]

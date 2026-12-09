
from pathlib import Path

import cv2
import numpy as np

from app.services.face_detection import detect_single_face


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "models"

RECOGNITION_MODEL = (
    MODEL_DIR / "face_recognition_sface_2021dec.onnx"
)


def generate_face_embedding(image_bytes: bytes):

    if not RECOGNITION_MODEL.exists():
        raise RuntimeError(
            f"SFace model not found: {RECOGNITION_MODEL}"
        )

    # Detect exactly one face
    image, face = detect_single_face(image_bytes)

    # Load SFace recognition model
    recognizer = cv2.FaceRecognizerSF.create(
        str(RECOGNITION_MODEL),
        ""
    )

    # Align and crop the detected face
    aligned_face = recognizer.alignCrop(
        image,
        face
    )

    # Generate numerical embedding
    feature = recognizer.feature(aligned_face)

    # Convert NumPy output into a Python list
    embedding = feature.flatten().astype(float).tolist()

    if not embedding:
        raise ValueError("Face embedding generation failed")

    return embedding

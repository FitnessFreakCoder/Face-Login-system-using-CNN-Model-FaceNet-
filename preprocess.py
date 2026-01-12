import os
import cv2
import numpy as np
from mtcnn import MTCNN
from facenet_model import Model

# Disable warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

Detector = MTCNN()
UPLOAD_FOLDER = "uploads"


def preprocess(image_path, image_size=(160, 160)):
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    result = Detector.detect_faces(image)
    if len(result) == 0:
        raise Exception("No face detected")
    elif len(result) > 1:
        raise Exception("Multiple faces detected")

    x, y, w, h = result[0]['box']
    x, y = max(0, x), max(0, y)

    face = image[y:y+h, x:x+w]
    face = cv2.resize(face, image_size).astype("float32")

    mean, std = face.mean(), face.std()
    face = (face - mean) / std

    return np.expand_dims(face, axis=0)


def get_latest_image(upload_dir=UPLOAD_FOLDER):
    files = [
        os.path.join(upload_dir, f)
        for f in os.listdir(upload_dir)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ]

    if not files:
        raise Exception("No images found in uploads folder")

    return max(files, key=os.path.getctime)


def get_face_embedding_from_path(image_path):
    face = preprocess(image_path)
    embedding = Model.predict(face)
    return embedding[0]   # (512,)

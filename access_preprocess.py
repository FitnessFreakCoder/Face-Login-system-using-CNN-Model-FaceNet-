import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import numpy as np
import cv2
from mtcnn import MTCNN
from facenet_model import Model   #  load FaceNet
from store_vectordb import store_in_faiss

# Disable warnings


detector = MTCNN()


def image_process(image_path, size=(160,160)):
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    result = detector.detect_faces(image)
    if len(result) == 0:
        raise Exception("No face found")
    elif len(result) > 1:
        raise Exception("Multiple faces found")

    x, y, w, h = result[0]['box']
    x, y = max(0, x), max(0, y)

    face = image[y:y+h, x:x+w]
    face = cv2.resize(face, size)

    mean, std = face.mean(), face.std()
    face = (face - mean) / std

    return np.expand_dims(face, axis=0)


# 🔹 Generate embeddings
def get_face_embedding(image_path):
    face = image_process(image_path)
    embedding = Model.predict(face)
    return embedding[0]   # (512,)


# 🔹 Process access list
ACCESS_DIR = "access_list"

embeddings_db = []   # list of 512-D vectors
labels_db = []       # corresponding usernames

for user in os.listdir(ACCESS_DIR):
    user_path = os.path.join(ACCESS_DIR, user)

    if not os.path.isdir(user_path):
        continue

    print(f"\n👤 Processing user: {user}")

    for img in os.listdir(user_path):
        if not img.lower().endswith((".png", ".jpg", ".jpeg")):
            continue

        img_path = os.path.join(user_path, img)

        try:
            embedding = get_face_embedding(img_path)
            embeddings_db.append(embedding)
            labels_db.append(user)

            print(f"  ✅ Embedded: {img}")

        except Exception as e:
            print(f"  ❌ Skipped {img}: {e}")


embeddings_db = np.array(embeddings_db)
labels_db = np.array(labels_db)

print("\n✅ All embeddings generated")
print("Embeddings shape:", embeddings_db.shape)   # (N, 512)
print("Labels shape:", labels_db.shape)

store_in_faiss(embeddings_db,labels_db)
print('Embeddings stored in Vector_db.')
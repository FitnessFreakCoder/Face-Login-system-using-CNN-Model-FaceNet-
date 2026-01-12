import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
from preprocess import get_face_embedding_from_path,get_latest_image
from facenet_model import Model
import numpy as np
from store_vectordb import load_vector_db

THRESHOLD = 0.85
TOP_k = 3

def verify_face():
    index,labels = load_vector_db()

    latest_image = get_latest_image()
    print("🔍 Verifying:", latest_image)

    query_embedding = get_face_embedding_from_path(latest_image)
    query_embedding = np.array([query_embedding]).astype("float32")

    D, I = index.search(query_embedding, k=TOP_k)
    print(D)
    print(I)
    distances = D[0]
    print('distance:',distances)
    matched_users = [labels[i] for i in I[0]]

    best_user = max(set(matched_users), key=matched_users.count)
    avg_distance = distances.mean()

    # 6️⃣ Decision
    if avg_distance < THRESHOLD:
        print(f"✅ ACCESS GRANTED → {best_user}")
        print("Average distance:", avg_distance)
        return True, best_user, avg_distance
    else:
        print("❌ ACCESS DENIED")
        print("Average distance:", avg_distance)
        return False, None, avg_distance



if __name__ == "__main__":
    verify_face()


import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import faiss
import numpy as np



Vector_db = 'vector_db'
embeddings_size = 512

os.makedirs(Vector_db,exist_ok=True)

def store_in_faiss(embeddings_db,labels_db):
    embeddigs = np.array(embeddings_db).astype('float32')

    index = faiss.IndexFlatL2(embeddings_size)

    index.add(embeddigs)

    faiss.write_index(index, f"{Vector_db}/face_index.faiss")
    np.save(f"{Vector_db}/labels.npy", labels_db)

    print("✅ Vector database stored successfully")
    print("Total vectors:", index.ntotal)


def load_vector_db():
    index = faiss.read_index(f"{Vector_db}/face_index.faiss")
    labels = np.load(f"{Vector_db}/labels.npy", allow_pickle=True)
    return index, labels    
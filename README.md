<img width="1313" height="462" alt="Screenshot 2026-01-12 213415" src="https://github.com/user-attachments/assets/264f1be6-311d-43f8-9699-b2b7a4aa8548" />
<img width="1872" height="981" alt="Screenshot 2026-01-12 213338" src="https://github.com/user-attachments/assets/974f0c72-a583-4e95-bdcf-da6775c5cb15" />
<img width="1300" height="548" alt="Screenshot 2026-01-12 213306" src="https://github.com/user-attachments/assets/5fcfe60a-bce5-4733-ad92-000866d0f6d5" />
<img width="1309" height="563" alt="Screenshot 2026-01-12 213158" src="https://github.com/user-attachments/assets/07cbc3fd-8e77-42db-ab9d-644b73f21908" />
<img width="1907" height="1083" alt="Screenshot 2026-01-12 213108" src="https://github.com/user-attachments/assets/493d14a7-362e-413d-a18b-252fd2545db0" />
# 🔐 Face Login System using Deep Learning & FAISS

A secure biometric authentication system that allows users to log in using their **face instead of passwords**.  
This project uses **FaceNet-based face embeddings** and a **FAISS vector database** for fast and accurate face verification.

---

## 🚀 Features

- Face-based user authentication
- Deep learning face embeddings (FaceNet)
- FAISS vector database for identity matching
- Web-based interface (HTML, CSS, JS)
- Real-time face upload & verification
- Secure, passwordless login

---

## 🧠 How It Works

1. **Face Registration**
   - User uploads or captures their face.
   - Face is detected and preprocessed.
   - FaceNet converts the face into a 128-D embedding vector.
   - The embedding is stored in a FAISS vector database with a user label.

2. **Face Login**
   - User provides a new face image.
   - The system generates an embedding.
   - FAISS searches for the nearest vector match.
   - If similarity score is above the threshold → access is granted.

---

## 📂 Project Structure

Face-Login-System/
│
├── app.py # Flask backend
├── facenet_model.py # FaceNet embedding model
├── preprocess.py # Face detection & preprocessing
├── store_vectordb.py # Store face embeddings into FAISS
├── verify_face.py # Face verification logic
├── access_preprocess.py # Access preprocessing
│
├── vector_db/
│ ├── face_index.faiss # FAISS vector index
│ └── labels.npy # User ID mapping
│
├── uploads/ # Uploaded face images
├── access_list/ # Authorized users
│
├── templates/
│ └── index.html # Web UI
│
├── static/
│ ├── style.css
│ └── script.js
│
└── requirements.txt

from flask import Flask, render_template, request, jsonify
import base64
import os
from datetime import datetime

app = Flask(__name__)

# ✅ Absolute uploads folder (recommended)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def get_images_latest_first():
    files = [
        os.path.join(UPLOAD_FOLDER, f)
        for f in os.listdir(UPLOAD_FOLDER)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ]

    # Sort by creation time → latest first
    files.sort(key=os.path.getctime, reverse=True)
    return files


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload-face", methods=["POST"])
def upload_face():
    data = request.json.get("image")
    if not data:
        return jsonify({"status": "error", "message": "No image provided"}), 400

    # Decode base64 image
    image_data = data.split(",")[1]
    image_bytes = base64.b64decode(image_data)

    filename = f"face_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    path = os.path.join(UPLOAD_FOLDER, filename)

    with open(path, "wb") as f:
        f.write(image_bytes)

    # 🔥 Get latest images
    images = get_images_latest_first()
    latest_image = images[0] if images else None

    # 🔐 OPTIONAL (recommended): keep only latest image
    for old_image in images[1:]:
        os.remove(old_image)

    return jsonify({
        "status": "success",
        "latest_image": latest_image
    })


if __name__ == "__main__":
    app.run(debug=True,port=5001)

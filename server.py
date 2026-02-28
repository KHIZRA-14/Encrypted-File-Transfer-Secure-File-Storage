from flask import Flask, request, send_file
import os
from keys import encrypt_data, decrypt_data

app = Flask(__name__)
UPLOAD_FOLDER = "storage"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

CHUNK_SIZE = 1024 * 1024  # 1MB

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    filename = file.filename

    encrypted_path = os.path.join(UPLOAD_FOLDER, filename + ".enc")

    with open(encrypted_path, "wb") as f:
        while True:
            chunk = file.stream.read(CHUNK_SIZE)
            if not chunk:
                break
            encrypted_chunk = encrypt_data(chunk)
            f.write(encrypted_chunk)

    return {"status": "File uploaded securely"}


@app.route("/download/<filename>", methods=["GET"])
def download(filename):
    encrypted_path = os.path.join(UPLOAD_FOLDER, filename + ".enc")

    decrypted_path = os.path.join(UPLOAD_FOLDER, "temp_" + filename)

    with open(encrypted_path, "rb") as f, open(decrypted_path, "wb") as out:
        while True:
            chunk = f.read(CHUNK_SIZE + 64)
            if not chunk:
                break
            decrypted_chunk = decrypt_data(chunk)
            out.write(decrypted_chunk)

    return send_file(decrypted_path, as_attachment=True)


if __name__ == "__main__":
    app.run(ssl_context="adhoc")  # HTTPS enabled
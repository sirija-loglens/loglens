import os
import tempfile
from flask import Flask, jsonify, request, send_from_directory
from engine import analyze_file

BASE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(BASE, "static")
DEMO_LOG = os.path.join(BASE, "..", "sample_logs", "demo.log")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024  # 200 MB upload limit


@app.route("/")
def home():
    return send_from_directory(STATIC, "index.html")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "success",
                    "message": "LogLens backend is running!"})


@app.route("/api/demo", methods=["GET"])
def demo():
    return jsonify(analyze_file(DEMO_LOG))


@app.route("/api/upload", methods=["POST"])
def upload():
    f = request.files.get("file")
    if not f or f.filename == "":
        return jsonify({"status": "error",
                        "message": "No file uploaded"}), 400
    fd, tmp_path = tempfile.mkstemp(suffix=".log")
    os.close(fd)
    try:
        f.save(tmp_path)  # saved to disk, then read line by line
        result = analyze_file(tmp_path)
    finally:
        os.remove(tmp_path)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
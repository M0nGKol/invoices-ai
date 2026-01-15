import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_DIR = os.path.join(BASE_DIR, "..", "uploads")

MAX_FILE_SIZE_MB = 10

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "pdf"}

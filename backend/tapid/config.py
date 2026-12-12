"""Centralised application settings loaded from backend/.env."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")


class Settings:
    mongo_url: str = os.environ["MONGO_URL"]
    db_name: str = os.environ["DB_NAME"]
    jwt_secret: str = os.environ["JWT_SECRET"]
    access_token_minutes: int = int(os.environ["ACCESS_TOKEN_MINUTES"])
    tap_token_ttl_seconds: int = int(os.environ["NFC_TOKEN_TTL_SECONDS"])
    admin_email: str = os.environ["ADMIN_EMAIL"].lower()
    admin_password: str = os.environ["ADMIN_PASSWORD"]
    demo_student_password: str = os.environ["DEMO_STUDENT_PASSWORD"]
    reader_api_keys: set[str] = {
        key.strip()
        for key in os.environ["READER_API_KEYS"].split(",")
        if key.strip()
    }

    # Cloudflare R2 (S3-compatible object storage)
    s3_endpoint_url: str = os.environ["S3_ENDPOINT_URL"]
    s3_access_key_id: str = os.environ["S3_ACCESS_KEY_ID"]
    s3_secret_access_key: str = os.environ["S3_SECRET_ACCESS_KEY"]
    s3_bucket: str = os.environ["S3_BUCKET"]
    s3_region: str = os.environ.get("S3_REGION", "auto")

    app_name: str = "tapid"


settings = Settings()

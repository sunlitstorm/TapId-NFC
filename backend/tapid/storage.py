"""Private object storage for student photos using Cloudflare R2."""
import logging
from functools import lru_cache

import boto3

from .config import settings

log = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def _get_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=settings.s3_endpoint_url,
        aws_access_key_id=settings.s3_access_key_id,
        aws_secret_access_key=settings.s3_secret_access_key,
        region_name=settings.s3_region,
    )


def init_storage() -> None:
    """Initialize the R2 client and verify that the configured bucket is accessible."""
    _get_s3_client().head_bucket(Bucket=settings.s3_bucket)
    log.info("Cloudflare R2 storage initialized successfully")


def put_object(path: str, data: bytes, content_type: str) -> dict:
    """Upload an object and return its storage key."""
    _get_s3_client().put_object(
        Bucket=settings.s3_bucket,
        Key=path,
        Body=data,
        ContentType=content_type,
    )
    return {"path": path}


def get_object(path: str) -> tuple[bytes, str]:
    """Retrieve an object and its content type."""
    response = _get_s3_client().get_object(
        Bucket=settings.s3_bucket,
        Key=path,
    )
    return response["Body"].read(), response.get(
        "ContentType", "application/octet-stream"
    )

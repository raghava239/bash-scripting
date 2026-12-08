import os
from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query
from google.cloud import firestore, storage
from google.api_core.exceptions import GoogleAPICallError, NotFound
from pydantic import BaseModel, Field, HttpUrl

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("GCP_PROJECT_ID")
BUCKET_NAME = os.environ.get("ARTIFACTS_BUCKET")

app = FastAPI(
    title="DubaiTech Job Agent API",
    version="0.1.0",
    description="Phase 1 API for job records and artifact storage.",
)

_firestore_client = None
_storage_client = None


def firestore_client():
    global _firestore_client
    if _firestore_client is None:
        _firestore_client = firestore.Client(project=PROJECT_ID)
    return _firestore_client


def storage_client():
    global _storage_client
    if _storage_client is None:
        _storage_client = storage.Client(project=PROJECT_ID)
    return _storage_client


class JobCreate(BaseModel):
    company: str = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=200)
    location: str = Field(default="Dubai, UAE", max_length=200)
    source: str = Field(min_length=1, max_length=100)
    url: HttpUrl
    description: str = Field(default="", max_length=30000)
    visa_sponsorship: Literal["confirmed", "relocation", "unknown", "not_offered"] = "unknown"


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "dubaitech-agent-api"}


@app.get("/readyz")
def readyz():
    if not PROJECT_ID:
        raise HTTPException(status_code=500, detail="GOOGLE_CLOUD_PROJECT is not configured")
    try:
        # A lightweight metadata call validates Firestore connectivity/permissions.
        firestore_client().collection("_health").limit(1).get()
        return {"status": "ready", "project": PROJECT_ID}
    except GoogleAPICallError as exc:
        raise HTTPException(status_code=503, detail=f"Firestore unavailable: {type(exc).__name__}")


@app.post("/api/v1/jobs", status_code=201)
def create_job(payload: JobCreate):
    try:
        job_id = str(uuid4())
        now = datetime.now(timezone.utc)
        record = payload.model_dump(mode="json")
        record.update({
            "job_id": job_id,
            "status": "discovered",
            "created_at": now,
            "updated_at": now,
        })
        firestore_client().collection("jobs").document(job_id).set(record)
        record["created_at"] = now.isoformat()
        record["updated_at"] = now.isoformat()
        return record
    except GoogleAPICallError as exc:
        raise HTTPException(status_code=503, detail=f"Could not save job: {type(exc).__name__}")


@app.get("/api/v1/jobs")
def list_jobs(limit: int = Query(default=25, ge=1, le=100)):
    try:
        docs = (
            firestore_client()
            .collection("jobs")
            .order_by("created_at", direction=firestore.Query.DESCENDING)
            .limit(limit)
            .stream()
        )
        items = []
        for doc in docs:
            item = doc.to_dict()
            for field in ("created_at", "updated_at"):
                value = item.get(field)
                if value and hasattr(value, "isoformat"):
                    item[field] = value.isoformat()
            items.append(item)
        return {"count": len(items), "items": items}
    except GoogleAPICallError as exc:
        raise HTTPException(status_code=503, detail=f"Could not list jobs: {type(exc).__name__}")


@app.get("/api/v1/storage/status")
def storage_status():
    if not BUCKET_NAME:
        raise HTTPException(status_code=500, detail="ARTIFACTS_BUCKET is not configured")
    try:
        bucket = storage_client().bucket(BUCKET_NAME)
        return {"bucket": BUCKET_NAME, "exists": bucket.exists()}
    except GoogleAPICallError as exc:
        raise HTTPException(status_code=503, detail=f"Storage unavailable: {type(exc).__name__}")

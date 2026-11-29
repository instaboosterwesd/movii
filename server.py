#!/usr/bin/env python3
"""
FastAPI server for NetMirror API - deployable to Railway.
Provides REST endpoints for search and video link extraction.
"""

import base64
import os
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests

app = FastAPI(title="NetMirror API Proxy")

BASE_URL = "https://net52.cc"
HEADERS = {
    "User-Agent": "NetMirror/3.1 (Android 14; ReactNative) /OS.Gatu v3.1",
    "X-Requested-With": "app.netmirror.nmv2",
    "Accept": "application/json",
}


class SearchResult(BaseModel):
    id: str
    t: str


class SearchResponse(BaseModel):
    status: str
    type: int
    head: str
    searchResult: list[SearchResult]


class VideoResponse(BaseModel):
    dlUrl: str | None = None
    status: str
    errorMsg: str = ""


@app.get("/api/search", response_model=SearchResponse)
async def search(q: str = Query(..., description="Search query")):
    """Search for movies/shows."""
    try:
        resp = requests.get(
            f"{BASE_URL}/mobile/search.php",
            headers=HEADERS,
            params={"q": q},
            timeout=15,
        )
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Upstream error: {e}")


@app.post("/api/video", response_model=VideoResponse)
async def get_video(content_id: str = Query(..., alias="id"), stream_domain: str = ""):
    """Get video download URL for a content ID."""
    try:
        stdata = base64.b64encode(content_id.encode()).decode()
        payload = {"stdata": stdata}
        if stream_domain:
            payload["streamDomain"] = stream_domain

        resp = requests.post(
            f"{BASE_URL}/streamtape.php",
            headers={**HEADERS, "Content-Type": "application/x-www-form-urlencoded"},
            data=payload,
            timeout=15,
        )
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Upstream error: {e}")


# Serve static HTML frontend
if os.path.exists("index.html"):
    app.mount("/static", StaticFiles(directory="."), name="static")

    @app.get("/")
    async def root():
        return FileResponse("index.html")


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
#!/usr/bin/env python3
"""
NetMirror API Client
Demonstrates search and video link extraction endpoints.
"""

import base64
import json
import sys
import requests


BASE_URL = "https://net52.cc"
HEADERS = {
    "User-Agent": "NetMirror/3.1 (Android 14; ReactNative) /OS.Gatu v3.1",
    "X-Requested-With": "app.netmirror.nmv2",
    "Accept": "application/json",
}


def search_movies(query: str) -> list[dict]:
    """Search for movies/shows by name."""
    url = f"{BASE_URL}/mobile/search.php"
    params = {"q": query}
    resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    return data.get("searchResult", [])


def get_video_link(content_id: str, stream_domain: str = "") -> str | None:
    """
    Get the final video download URL.
    The stdata parameter is base64-encoded content ID.
    """
    url = f"{BASE_URL}/streamtape.php"
    stdata = base64.b64encode(content_id.encode()).decode()
    payload = {"stdata": stdata}
    if stream_domain:
        payload["streamDomain"] = stream_domain

    resp = requests.post(
        url,
        headers={**HEADERS, "Content-Type": "application/x-www-form-urlencoded"},
        data=payload,
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json()
    if data.get("status") == "success":
        return data.get("dlUrl")
    return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python netmirror_api.py <search_query>")
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    print(f"Searching for: {query}\n")

    results = search_movies(query)
    if not results:
        print("No results found.")
        return

    print(f"{'ID':<15} {'Title'}")
    print("-" * 50)
    for item in results:
        print(f"{item['id']:<15} {item['t']}")

    print("\nFetching video links...\n")
    for item in results:
        dl_url = get_video_link(item["id"])
        status = dl_url or "Failed"
        print(f"{item['t']} ({item['id']}): {status}")


if __name__ == "__main__":
    main()
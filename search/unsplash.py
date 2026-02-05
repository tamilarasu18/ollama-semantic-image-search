"""
Unsplash image search integration.
Free API: https://unsplash.com/developers
"""

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from config import UNSPLASH_ACCESS_KEY, MAX_RESULTS_PER_SOURCE, REQUEST_TIMEOUT


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((httpx.ConnectError, httpx.ReadTimeout, httpx.ConnectTimeout)),
    reraise=True
)
async def search_unsplash(query: str) -> list[dict]:
    """
    Search for images on Unsplash.
    
    Args:
        query: Search query string
        
    Returns:
        List of image results with url, thumbnail, author, and source
    """
    if not UNSPLASH_ACCESS_KEY:
        return []

    url = "https://api.unsplash.com/search/photos"
    params = {
        "query": query,
        "per_page": MAX_RESULTS_PER_SOURCE,
        "orientation": "landscape"
    }
    headers = {
        "Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"
    }

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()

            results = []
            for photo in data.get("results", []):
                results.append({
                    "source": "unsplash",
                    "id": photo.get("id"),
                    "url": photo.get("urls", {}).get("regular"),
                    "thumbnail": photo.get("urls", {}).get("thumb"),
                    "author": photo.get("user", {}).get("name"),
                    "author_url": photo.get("user", {}).get("links", {}).get("html"),
                    "download_url": photo.get("links", {}).get("download"),
                    "alt_description": photo.get("alt_description", ""),
                    "license": "Unsplash License (Free)"
                })
            return results
    except Exception as e:
        print(f"Unsplash search error: {e}")
        return []

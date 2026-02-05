"""
Pexels image search integration.
Free API: https://www.pexels.com/api/
"""

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from config import PEXELS_API_KEY, MAX_RESULTS_PER_SOURCE, REQUEST_TIMEOUT


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((httpx.ConnectError, httpx.ReadTimeout, httpx.ConnectTimeout)),
    reraise=True
)
async def search_pexels(query: str) -> list[dict]:
    """
    Search for images on Pexels.
    
    Args:
        query: Search query string
        
    Returns:
        List of image results with url, thumbnail, author, and source
    """
    if not PEXELS_API_KEY:
        return []

    url = "https://api.pexels.com/v1/search"
    params = {
        "query": query,
        "per_page": MAX_RESULTS_PER_SOURCE,
        "orientation": "landscape"
    }
    headers = {
        "Authorization": PEXELS_API_KEY
    }

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()

            results = []
            for photo in data.get("photos", []):
                results.append({
                    "source": "pexels",
                    "id": photo.get("id"),
                    "url": photo.get("src", {}).get("large"),
                    "thumbnail": photo.get("src", {}).get("small"),
                    "author": photo.get("photographer"),
                    "author_url": photo.get("photographer_url"),
                    "download_url": photo.get("src", {}).get("original"),
                    "alt_description": photo.get("alt", ""),
                    "license": "Pexels License (Free)"
                })
            return results
    except Exception as e:
        print(f"Pexels search error: {e}")
        return []

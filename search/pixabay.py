"""
Pixabay image search integration.
Free API: https://pixabay.com/api/docs/
"""

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from config import PIXABAY_API_KEY, MAX_RESULTS_PER_SOURCE, REQUEST_TIMEOUT


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type((httpx.ConnectError, httpx.ReadTimeout, httpx.ConnectTimeout)),
    reraise=True
)
async def search_pixabay(query: str) -> list[dict]:
    """
    Search for images on Pixabay.
    
    Args:
        query: Search query string
        
    Returns:
        List of image results with url, thumbnail, author, and source
    """
    if not PIXABAY_API_KEY:
        return []

    url = "https://pixabay.com/api/"
    params = {
        "key": PIXABAY_API_KEY,
        "q": query,
        "per_page": MAX_RESULTS_PER_SOURCE,
        "orientation": "horizontal",
        "safesearch": "true",
        "image_type": "photo"
    }

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()

            results = []
            for photo in data.get("hits", []):
                results.append({
                    "source": "pixabay",
                    "id": photo.get("id"),
                    "url": photo.get("largeImageURL"),
                    "thumbnail": photo.get("previewURL"),
                    "author": photo.get("user"),
                    "author_url": f"https://pixabay.com/users/{photo.get('user')}-{photo.get('user_id')}/",
                    "download_url": photo.get("largeImageURL"),
                    "alt_description": photo.get("tags", ""),
                    "license": "Pixabay License (Free)"
                })
            return results
    except Exception as e:
        print(f"Pixabay search error: {e}")
        return []

"""
FastAPI entry point for the AI-powered image search API.

Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from orchestrator import ImageSearchOrchestrator


app = FastAPI(
    title="AI Image Search API",
    description="Search non-copyright images with AI-powered prompt improvement using Ollama + gemma3:4b",
    version="1.0.0"
)

# Enable CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize orchestrator
orchestrator = ImageSearchOrchestrator()


class SearchRequest(BaseModel):
    """Request model for image search."""
    query: str
    improve_prompt: bool = True


class ImageResult(BaseModel):
    """Model for a single image result."""
    source: str
    id: str | int
    url: str
    thumbnail: str
    author: str
    author_url: str | None
    download_url: str | None
    alt_description: str
    license: str


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "AI Image Search API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "search": "/search?q=your+query",
            "health": "/health"
        }
    }


@app.get("/health")
async def health_check():
    """Check the health of all services."""
    return await orchestrator.check_health()


@app.get("/search")
async def search_images(
    q: str = Query(..., description="Search query", min_length=1),
    improve: bool = Query(True, description="Use AI to improve the search prompt")
):
    """
    Search for non-copyright images across multiple sources.
    
    - **q**: Your search query (e.g., "sunset beach")
    - **improve**: Set to true to use AI prompt improvement (default: true)
    
    Returns images from Unsplash, Pexels, and Pixabay with proper attribution.
    """
    return await orchestrator.search(q, improve_prompt=improve)


@app.post("/search")
async def search_images_post(request: SearchRequest):
    """
    Search for non-copyright images (POST version).
    
    Send a JSON body with:
    - **query**: Your search query
    - **improve_prompt**: Whether to use AI improvement (default: true)
    """
    return await orchestrator.search(request.query, improve_prompt=request.improve_prompt)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

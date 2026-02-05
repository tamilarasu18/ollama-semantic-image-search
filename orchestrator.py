"""
Orchestrator for the full AI-powered image search flow.
"""

import asyncio
from ai import PromptImprover, QueryGenerator, OllamaClient
from search import search_unsplash, search_pexels, search_pixabay


class ImageSearchOrchestrator:
    """Orchestrates the full AI-powered image search pipeline."""

    def __init__(self):
        self.client = OllamaClient()
        self.prompt_improver = PromptImprover(self.client)
        self.query_generator = QueryGenerator(self.client)

    async def search(self, user_query: str, improve_prompt: bool = True) -> dict:
        """
        Execute the full AI-powered image search pipeline.
        
        Args:
            user_query: The user's original search query
            improve_prompt: Whether to use AI to improve the prompt
            
        Returns:
            Dictionary with original_query, improved_query, and images
        """
        # Step 1: Improve the prompt using AI
        if improve_prompt:
            improved_query = await self.prompt_improver.improve(user_query)
        else:
            improved_query = user_query

        # Step 2: Search all sources in parallel
        unsplash_results, pexels_results, pixabay_results = await asyncio.gather(
            search_unsplash(improved_query),
            search_pexels(improved_query),
            search_pixabay(improved_query),
            return_exceptions=True
        )

        # Handle any exceptions
        if isinstance(unsplash_results, Exception):
            unsplash_results = []
        if isinstance(pexels_results, Exception):
            pexels_results = []
        if isinstance(pixabay_results, Exception):
            pixabay_results = []

        # Combine results
        all_images = unsplash_results + pexels_results + pixabay_results

        return {
            "original_query": user_query,
            "improved_query": improved_query,
            "total_results": len(all_images),
            "sources": {
                "unsplash": len(unsplash_results),
                "pexels": len(pexels_results),
                "pixabay": len(pixabay_results)
            },
            "images": all_images
        }

    async def check_health(self) -> dict:
        """Check the health of all services."""
        ollama_available = await self.client.is_available()
        
        return {
            "ollama": {
                "available": ollama_available,
                "model": self.client.model
            },
            "api_keys_configured": {
                "unsplash": bool(await self._check_api("unsplash")),
                "pexels": bool(await self._check_api("pexels")),
                "pixabay": bool(await self._check_api("pixabay"))
            }
        }

    async def _check_api(self, source: str) -> bool:
        """Check if an API key is configured."""
        from config import UNSPLASH_ACCESS_KEY, PEXELS_API_KEY, PIXABAY_API_KEY
        
        if source == "unsplash":
            return bool(UNSPLASH_ACCESS_KEY)
        elif source == "pexels":
            return bool(PEXELS_API_KEY)
        elif source == "pixabay":
            return bool(PIXABAY_API_KEY)
        return False

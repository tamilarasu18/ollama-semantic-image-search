"""
Search query generation using Ollama LLM.
"""

from .ollama_client import OllamaClient


class QueryGenerator:
    """Generates multiple search queries from a single prompt."""

    SYSTEM_PROMPT = """You are an expert at generating image search queries.
Given a description, generate 3 different search queries that could find relevant images.

Rules:
1. Each query should be 2-4 words
2. Use different angles/perspectives for variety
3. Return ONLY the queries, one per line
4. No numbering, bullets, or explanations"""

    def __init__(self, client: OllamaClient = None):
        self.client = client or OllamaClient()

    async def generate_queries(self, description: str) -> list[str]:
        """
        Generate multiple search queries from a description.
        
        Args:
            description: The image description
            
        Returns:
            List of search queries
        """
        user_prompt = f"Generate search queries for: {description}"
        
        try:
            response = await self.client.generate(
                prompt=user_prompt,
                system_prompt=self.SYSTEM_PROMPT
            )
            
            # Parse response into list of queries
            queries = [
                q.strip().strip('"').strip("'")
                for q in response.strip().split("\n")
                if q.strip()
            ]
            return queries[:3] if queries else [description]
        except Exception as e:
            print(f"Query generation failed: {e}")
            return [description]

"""
Prompt improvement using Ollama LLM.
"""

from .ollama_client import OllamaClient


class PromptImprover:
    """Improves user prompts for better image search results."""

    SYSTEM_PROMPT = """You are an expert at improving image search prompts.
Your task is to take a user's simple image search query and enhance it to get better, more relevant results from stock photo engines.

Rules:
1. Keep the improved prompt concise (10-15 words)
2. Add high-value stylistic keywords like "cinematic lighting", "professional photography", "4k", "golden hour"
3. Focus on creating a vivid visual description
4. Do NOT add quotes or explanations
5. Return ONLY the improved prompt"""

    def __init__(self, client: OllamaClient = None):
        self.client = client or OllamaClient()

    async def improve(self, original_prompt: str) -> str:
        """
        Improve a search prompt for better image results.
        
        Args:
            original_prompt: The user's original search query
            
        Returns:
            An improved, more descriptive prompt
        """
        user_prompt = f"Improve this image search prompt: {original_prompt}"
        
        try:
            improved = await self.client.generate(
                prompt=user_prompt,
                system_prompt=self.SYSTEM_PROMPT
            )
            # Clean up the response
            improved = improved.strip().strip('"').strip("'")
            return improved if improved else original_prompt
        except Exception as e:
            print(f"Prompt improvement failed: {e}")
            return original_prompt

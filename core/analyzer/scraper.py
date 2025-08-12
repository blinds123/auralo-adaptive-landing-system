"""
Jina AI-powered web scraper for competitor analysis.
"""

import httpx
from typing import Optional, Dict, Any
import asyncio
from datetime import datetime
import json


class JinaScraper:
    """
    Scrapes competitor websites using Jina AI API.
    """
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://r.jina.ai/"
        self.headers = {
            "Authorization": f"Bearer {api_key}"
        }
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def scrape(self, url: str, retry: int = 3) -> Dict[str, Any]:
        """
        Scrape a URL with automatic retry on failure.
        
        Args:
            url: Target URL to scrape
            retry: Number of retry attempts
            
        Returns:
            Scraped content and metadata
        """
        for attempt in range(retry):
            try:
                response = await self.client.get(
                    f"{self.base_url}{url}",
                    headers=self.headers
                )
                
                if response.status_code == 200:
                    content = response.text
                    
                    # Check if content is minimal (likely failed scrape)
                    if len(content) < 500 and attempt < retry - 1:
                        await asyncio.sleep(2 ** attempt)  # Exponential backoff
                        continue
                    
                    return {
                        "url": url,
                        "content": content,
                        "scraped_at": datetime.now().isoformat(),
                        "attempt": attempt + 1,
                        "status": "success"
                    }
                
            except Exception as e:
                if attempt < retry - 1:
                    await asyncio.sleep(2 ** attempt)
                    continue
                else:
                    return {
                        "url": url,
                        "content": None,
                        "error": str(e),
                        "status": "failed"
                    }
        
        return {
            "url": url,
            "content": None,
            "error": "Max retries exceeded",
            "status": "failed"
        }
    
    async def scrape_multiple(self, urls: list) -> list:
        """
        Scrape multiple URLs concurrently.
        
        Args:
            urls: List of URLs to scrape
            
        Returns:
            List of scraped results
        """
        tasks = [self.scrape(url) for url in urls]
        results = await asyncio.gather(*tasks)
        return results
    
    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
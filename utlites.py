#

# takes url of weather api and returns json data 
import httpx        
from typing import Any


async def fetch_weather_data(url: str) -> dict[str,Any]|None:
    """make a weather request to the api wth proper error handling """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise RuntimeError(f"HTTP error occurred: {e}") 
        

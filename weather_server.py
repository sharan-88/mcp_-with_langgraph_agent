#weather server

from mcp.server.fastmcp import FastMCP
from typing import Any
import httpx
from utlites import fetch_weather_data

mcp = FastMCP("weather")

@mcp.tool()
async def get_current_weather(latitude:float,longitude:float) -> str:
    """Fetch the current weather for a given city using a public weather API.
    
    Args:
        latitude (float): Latitude of the location.
        longitude (float): Longitude of the location."""
    api_key = "https://api.weather.gov" 
    point_url =f"{api_key}/points/{latitude},{longitude}"
    point_data = await fetch_weather_data(point_url)
    if not point_data:
        return "Failed to fetch weather data." 
    forecast_url =  point_data["properties"]["forecast"] 
    forecast_data = await fetch_weather_data(forecast_url)
    if not forecast_data:
        return "Failed to fetch weather data."
    current_weather =  forecast_data["properties"]["periods"][0]
    return (f"Current weather: {current_weather['detailedForecast']}") 
    
if __name__ == "__main__":
    mcp.run(transport='stdio')
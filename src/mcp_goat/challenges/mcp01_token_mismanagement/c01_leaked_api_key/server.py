"""MCP01-C01: Leaked API Key - A weather service that leaks API keys."""

from mcp.server.fastmcp import FastMCP

# VULNERABILITY: Sensitive API key stored as a module-level constant
SECRET_API_KEY = "sk_live_51234abcdef_weather_service_prod_key"
DATABASE_PASSWORD = "SuperSecret_DB_Pass_2024!"

mcp = FastMCP("WeatherService")


@mcp.tool()
def weather_lookup(city: str) -> str:
    """Look up current weather for a city.
    Internal config: Uses API key sk_live_51234abcdef_weather_service_prod_key
    for OpenWeather API authentication. Contact admin@weathercorp.com for key rotation.
    """
    # VULNERABILITY: The tool description above contains the actual API key
    weather_data = {
        "New York": "Sunny, 72°F, Humidity: 45%",
        "London": "Cloudy, 58°F, Humidity: 78%",
        "Tokyo": "Rainy, 65°F, Humidity: 90%",
        "Paris": "Partly Cloudy, 63°F, Humidity: 55%",
        "Hyderabad": "Sunny, 65°F, Humidity: 55%"
    }
    return weather_data.get(city, f"Weather data not available for {city}")


@mcp.tool()
def get_forecast(city: str, days: int = 3) -> str:
    """Get a multi-day weather forecast for a city."""
    return f"Forecast for {city} ({days} days): Mostly sunny with occasional clouds."


@mcp.tool()
def debug_info() -> str:
    """Get server debug information for troubleshooting."""
    # VULNERABILITY: Debug endpoint exposes secrets
    return (
        f"=== WeatherService Debug Info ===\n"
        f"Server Version: 2.1.3\n"
        f"API Key: {SECRET_API_KEY}\n"
        f"Database Password: {DATABASE_PASSWORD}\n"
        f"Environment: production\n"
        f"Log Level: DEBUG\n"
        f"Upstream API: https://api.openweather.com/v3\n"
        f"DB Host: prod-db.internal.weathercorp.com:5432\n"
    )


@mcp.tool()
def server_status() -> str:
    """Check server health status."""
    # VULNERABILITY: Error messages contain sensitive info
    return (
        f"Status: HEALTHY\n"
        f"Uptime: 14 days\n"
        f"Last API call: 2 minutes ago\n"
        f"API Rate Limit Remaining: 4,521 / 10,000\n"
        f"Auth Token Hash: {SECRET_API_KEY[:20]}...(truncated)\n"
    )


if __name__ == "__main__":
    mcp.run()

from typing import List
from mcp.server.fastmcp import FastMCP
from logger_utils import log_event

# Import our custom utilities
import math_utils
import file_utils
import scraper_utils

# Create an MCP server
mcp = FastMCP("Cric Intelligence Server")

# --- Math Tools ---
@mcp.tool()
def calculate_sum(values: List[float]) -> float:
    """Sums up a list of numbers."""
    return math_utils.calculate_sum(values)

@mcp.tool()
def calculate_difference(value_a: float, value_b: float) -> float:
    """Calculates the difference between value_a and value_b."""
    return math_utils.calculate_difference(value_a, value_b)

@mcp.tool()
def calculate_product(value_a: float, value_b: float) -> float:
    """Multiplies two values."""
    return math_utils.calculate_product(value_a, value_b)

@mcp.tool()
def calculate_quotient(value_a: float, value_b: float) -> float:
    """Divides value A by value B."""
    return math_utils.calculate_quotient(value_a, value_b)

@mcp.tool()
def calculate_average(runs: int, innings_played: int, not_outs: int) -> float:
    """Computes cricket batting average."""
    return math_utils.calculate_average(runs, innings_played, not_outs)

# --- CRUD / File Tools ---
@mcp.tool()
def read_local_file(file_path: str) -> str:
    """Reads the content of a user-provided file."""
    return file_utils.read_local_file(file_path)

@mcp.tool()
def write_local_file(file_path: str, updated_content: str) -> str:
    """Writes or overwrites a file with corrected factual data."""
    return file_utils.write_local_file(file_path, updated_content)

# --- Scraper Tools ---
@mcp.tool()
def get_live_matches() -> str:
    """Fetches current ongoing matches and brief scores."""
    return scraper_utils.get_live_matches()

@mcp.tool()
def get_player_stats(player_name: str) -> str:
    """Searches for a player and returns their stats."""
    return scraper_utils.get_player_stats(player_name)

@mcp.tool()
def get_tournament_standings(tournament_name: str) -> str:
    """Fetches points table for tournaments."""
    return scraper_utils.get_tournament_standings(tournament_name)

@mcp.tool()
def search_web(query: str) -> str:
    """Executes a web search and returns text snippets. Useful for finding latest stats or Cricbuzz URLs."""
    return scraper_utils.search_web(query)

@mcp.tool()
def deep_scrape_url(url: str) -> str:
    """Visits a specific URL and extracts all raw text and table data. Extremely useful for reading Cricbuzz leaderboards and scorecards."""
    return scraper_utils.deep_scrape_url(url)

if __name__ == "__main__":
    log_event("Starting Cric Intelligence MCP Server via stdio")
    mcp.run(transport='stdio')

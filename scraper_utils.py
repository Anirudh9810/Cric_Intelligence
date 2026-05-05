import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from logger_utils import log_event

def get_live_matches() -> str:
    """Fetches current ongoing matches and brief scores."""
    log_event("get_live_matches called")
    try:
        # Simple scraping from cricbuzz live scores page
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get("https://www.cricbuzz.com/cricket-match/live-scores", headers=headers)
        if response.status_code != 200:
            return "Failed to fetch live matches."
        
        soup = BeautifulSoup(response.content, 'html.parser')
        matches = soup.find_all('div', class_='cb-mtch-lst')
        results = []
        for match in matches[:5]: # Top 5 matches
            title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr')
            score_elem = match.find('div', class_='cb-lv-scrs-col')
            if title_elem and score_elem:
                results.append(f"{title_elem.text.strip()} - {score_elem.text.strip()}")
        
        if not results:
            return "No live matches found or scraping format changed."
        return "\n".join(results)
    except Exception as e:
        log_event(f"Error in get_live_matches: {e}")
        return f"Error fetching live matches: {e}"

def get_player_stats(player_name: str) -> str:
    """Searches for a player and returns their stats."""
    log_event(f"get_player_stats called for: {player_name}")
    try:
        # This is a basic simulation of scraping. In reality, searching and parsing specific player pages
        # requires a robust scraping pipeline.
        headers = {'User-Agent': 'Mozilla/5.0'}
        # Try a quick wikipedia summary for the player
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{player_name.replace(' ', '_')}"
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            extract = data.get('extract', 'No details found.')
            return f"Stats/Details for {player_name}:\n{extract}"
        return f"Could not fetch data for {player_name} directly. Please try a more specific name."
    except Exception as e:
        log_event(f"Error in get_player_stats: {e}")
        return f"Error fetching player stats: {e}"

def get_tournament_standings(tournament_name: str) -> str:
    """Fetches points table for tournaments."""
    log_event(f"get_tournament_standings called for: {tournament_name}")
    # Placeholder for actual complex scraping logic
    return f"Standings for {tournament_name} are currently unavailable via direct scrape. Please check official sources."

def search_web(query: str) -> str:
    """Executes a web search and returns text snippets. Useful for finding latest stats."""
    log_event(f"search_web called for query: {query}")
    try:
        results = DDGS().text(query, max_results=5)
        if not results:
            return f"No search results found for '{query}'"
        
        snippets = []
        for i, res in enumerate(results):
            snippets.append(f"Result {i+1}: {res.get('body', '')} (Source: {res.get('href', '')})")
            
        return "\n\n".join(snippets)
    except Exception as e:
        log_event(f"Error in search_web: {e}")
        return f"Error executing web search: {e}"

def deep_scrape_url(url: str) -> str:
    """Visits a specific URL and extracts all text and table data. Use this after finding a Cricbuzz URL via Google."""
    log_event(f"deep_scrape_url called for: {url}")
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return f"Failed to retrieve URL. Status Code: {response.status_code}"
            
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer"]):
            script.decompose()
            
        # Get text
        text = soup.get_text(separator=' ', strip=True)
        
        # Truncate text to avoid massive token usage (first 15000 chars should cover most stats tables)
        if len(text) > 15000:
            text = text[:15000] + "... [Content Truncated]"
            
        return text
    except Exception as e:
        log_event(f"Error in deep_scrape_url: {e}")
        return f"Error scraping URL: {e}"



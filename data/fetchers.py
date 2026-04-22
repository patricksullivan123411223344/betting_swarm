"""
NBA API, Odds API, injury feed calls

"""
import os 
import requests 
from datetime import datetime, timezone 

# API Keys
odds_api_key = os.getenv("the_odds_key")

# The Odds Variables 
BASE_URL = "https://api.the-odds-api.com/v4"
NBA_SPORT_KEY = "basketball_nba"
PROP_MARKETS = ["player_points", "player_rebounds", "player_assists"]
REGIONS = "us"
ODDS_FORMAT = "american"
DATE_FORMAT = "iso"
BOOKMAKERS = None

def _get(endpoint: str, params: dict) -> dict:
    """Small helper so we do not repeat the same requests.get logic everywhere"""
    if not odds_api_key:
        raise ValueError("Missing odds_api_key in enviornment variables")
    
    url = f"{BASE_URL}{endpoint}"
    params = params or {}
    params["apiKey"] = odds_api_key

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json

def fetch_todays_games():
    """Fetch NBA games with basic market info. This is the first pass for populating "games" table"""
    endpoint = f"/sports/{NBA_SPORT_KEY}/odds"

    params = {
        "regions": REGIONS,
        "markets": "spread,totals",
        "oddsFormat": ODDS_FORMAT,
        "dateFormat": DATE_FORMAT
    }

    data = _get(endpoint, params)
    fetched_at = datetime.now(timezone.utc).isoformat()

    normalized_games = []

    for game in data:
        spread_value = None
        total_value = None

        bookmakers = game.get("bookmakers", [])
        # if bookmakers:
            # continue with logic later


# def fetch_prop_lines(event_id):



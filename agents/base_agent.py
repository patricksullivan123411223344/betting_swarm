"""
Shared interface that all agents will inherit.
Agents will take in a PlayerGameContext object and output an AgentSignal object.

All data classes that feed into PlayerGameContext are stored in here including:
- PlayerGameContext
- PropMarket
- MatchupData
- NewsData
- PlayerRecentGame

"""
from dataclasses import dataclass, field
from datetime import datetime, date, timedelta
from typing import Literal, Optional, List
import math

PropType = Literal["points", "rebounds", "assists"]
Confidence = Literal["low", "medium", "high"]
HomeAway = Literal["home", "away"]
BetDirection = Literal["over", "under"]

class BaseAgent:
    def __init__(self, config: dict):
        self.config = config
    
    def analyze(self, context: PlayerGameContext) -> AgentSignal:
        raise NotImplementedError("Subclasses must implement this method")
    
    def is_data_fresh(self, fetched_at: datetime | None) -> bool:
        if fetched_at is None:
            return False
        
        ttl_minutes = self.config.get("DATA_TTL_MINUTES", 60)
        return datetime.now() - fetched_at <= timedelta(minutes=ttl_minutes)

@dataclass
class AgentSignal:
    agent_name: str
    score: float              # 0.0 = strong under, 1.0 = strong over
    confidence: Confidence    # "low" | "medium" | "high"
    reasoning: str            # human-readable explanation string
    data_fresh: bool          # was data pulled within the last hour?
    skip: bool                # True = agent says we do not bet this prop
    skip_reason: str          # why was the skip triggered? human=readable explanation string

@dataclass
class PlayerRecentGame:
    game_date: date
    opponent: str
    home_away: HomeAway
    minutes: float
    points: float
    rebounds: float
    assists: float
    usage_pct: Optional[float] = None
    pace: Optional[float] = None

@dataclass
class PropMarket:
    prop_type: PropType
    line: float
    over_odds: int
    under_odds: int
    opening_line: Optional[float] = None
    book: Optional[str] = None
    consensus_line: Optional[float] = None
    consensus_over_odds: Optional[int] = None
    consensus_under_odds: Optional[int] = None
    fetched_at: Optional[datetime] = None 

@dataclass
class MatchupData:
    opponent_def_rank_vs_position: Optional[int] = None
    opponent_allowed_to_position: Optional[float] = None
    opponent_pace: Optional[float] = None
    league_avg_pace: Optional[float] = None
    opponent_last5_def_trend: Optional[float] = None
    game_spread: Optional[float] = None
    game_to: Optional[float] = None

@dataclass
class NewsData:
    raw_news_text: str = ""
    player_is_gtd: bool = False
    player_is_out: bool = False
    key_teammate_out: bool = False
    estimated_minutes_delta: Optional[int] = None
    news_fetched_at: Optional[datetime] = None

@dataclass
class PlayerGameContext:
    player_id: str
    player_name: str
    team: str
    opponent: str
    position: str
    game_date: date
    home_away: HomeAway
    rest_days: int

    market: PropMarket
    matchup: MatchupData
    news: NewsData

    recent_games: List[PlayerRecentGame] = field(default_factory=list)

    season_avg: Optional[float] = None
    avg_10g: Optional[float] = None
    away_avg: Optional[float] = None
    home_avg: Optional[float] = None
    avg_minutes_5g: Optional[float] = None
    season_minutes_avg: Optional[float] = None
    usage_pct_5g: Optional[float] = None
    stats_fetched_at: Optional[datetime] = None
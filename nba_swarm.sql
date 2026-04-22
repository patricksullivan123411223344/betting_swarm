-- NBA SWarm v1 schema for Supabase/Postgres
-- Based on the core architecture tables plus added support for games, 
-- injuries, news, and matchup statistics

CREATE TABLE IF NOT EXISTS game_logs (
    id BIGSERIAL PRIMARY KEY,
    player_id TEXT,
    player_name TEXT NOT NULL,
    team TEXT,
    opponent TEXT NOT NULL,
    game_date DATE NOT NULL,
    home_away TEXT NOT NULL,
    minutes NUMERIC(6,2),
    points NUMERIC(6,2),
    rebounds NUMERIC(6,2),
    assists NUMERIC(6,2),
    fg_pct NUMERIC(5,3),
    usage_pct NUMERIC(6,2),
    pace NUMERIC(8,2),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS games (
    id BIGSERIAL PRIMARY KEY,
    external_game_id TEXT,
    game_date DATE NOT NULL,
    start_time TIMESTAMPTZ,
    home_team TEXT NOT NULL,
    away_team TEXT NOT NULL,
    home_team_abbr TEXT,
    away_team_abbr TEXT,
    spread NUMERIC(6,2),
    total NUMERIC(6,2),
    status TEXT,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS prop_lines (
    id BIGSERIAL PRIMARY KEY,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    game_date DATE NOT NULL,
    player_id TEXT,
    player_name TEXT NOT NULL,
    prop_type TEXT NOT NULL,
    line NUMERIC(6,2) NOT NULL,
    over_odds INTEGER,
    under_odds INTEGER,
    book TEXT,
    opening_line NUMERIC(6,2),
    external_game_id TEXT
);

CREATE TABLE IF NOT EXISTS injury_reports (
    id BIGSERIAL PRIMARY KEY,
    player_id TEXT,
    player_name TEXT NOT NULL,
    team TEXT,
    game_date DATE,
    status TEXT,
    game_time_decision BOOLEAN DEFAULT FALSE,
    is_out BOOLEAN DEFAULT FALSE,
    key_teammate_out BOOLEAN DEFAULT FALSE,
    minutes_impact INTEGER,
    severity TEXT,
    raw_text TEXT,
    source TEXT,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS matchup_stats (
    id BIGSERIAL PRIMARY KEY,
    game_date DATE NOT NULL,
    opponent TEXT NOT NULL,
    opponent_abbr TEXT,
    position TEXT NOT NULL,
    prop_type TEXT NOT NULL,
    opp_def_rank INTEGER,
    opp_allowed NUMERIC(8,2),
    opp_pace NUMERIC(8,2),
    league_avg_pace NUMERIC(8,2),
    opp_last5_def_trend NUMERIC(8,2),
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS signals (
    id BIGSERIAL PRIMARY KEY,
    signal_date TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    game_date DATE,
    player_id TEXT,
    player_name TEXT NOT NULL,
    prop_type TEXT NOT NULL,
    direction TEXT,
    line NUMERIC(6,2),
    model_prob NUMERIC(8,4),
    ev NUMERIC(8,4),
    kelly_size NUMERIC(10,2),
    composite_score NUMERIC(8,4),
    confidence TEXT,
    bet_placed BOOLEAN DEFAULT FALSE,
    closing_line NUMERIC(6,2),
    outcome TEXT,
    reasoning TEXT
);

CREATE INDEX IF NOT EXISTS idx_game_logs_player_date
ON game_logs (player_name, game_date DESC);

CREATE INDEX IF NOT EXISTS idx_prop_lines_player_prop_date
ON prop_lines (player_name, prop_type, fetched_at DESC);

CREATE INDEX IF NOT EXISTS idx_injury_reports_player_date
ON injury_reports (player_name, fetched_at DESC);

CREATE INDEX IF NOT EXISTS idx_matchup_stats_lookup
ON matchup_stats (game_date, opponent, position, prop_type);

CREATE INDEX IF NOT EXISTS idx_games_date 
ON games (game_date);
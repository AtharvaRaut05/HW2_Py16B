### YOUR IMPORTS HERE ###
import pandas as pd
import numpy as np

# List of columns we want to keep
COLS = ['year', 'PLAYER', 'TEAM', 'GP', 'PTS', 'REB', 'AST', 'STL', 'BLK']

def read_NBA_stats(url: str) -> pd.DataFrame:
    """Read NBA regular-season CSV keep only the required columns."""
    df = pd.read_csv(url, usecols=COLS)
    return df[COLS].copy()

def convert_to_averages(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df where COLS are per-game averages rounded to 1 decimal."""
    out = df[COLS].copy()
    denom = out['GP'].replace(0, pd.NA)  # Turns zeros into NA
    for i in ['PTS', 'REB', 'AST', 'STL', 'BLK']:
        out[i] = (out[i] / denom).round(1)   #Loop through and divide by GP 
    return out

def player_stat(df: pd.DataFrame, player: str, season: str, stat: str) -> pd.DataFrame:
    """
    Returns a 1-row df with the stat for player in season.
    Columns: ['year','PLAYER','TEAM', stat, value]. The index gets reset to 0.
    """
    mask = (df['PLAYER'].str.casefold() == player.casefold()) & (df['year'] == season) #filters by player and season
    out = df.loc[mask, ['year', 'PLAYER', 'TEAM', stat]].iloc[:1].copy() #Makes sure only one player is returned
    out['stat'] = stat #makes stat column the name of the stat
    out['value'] = out[stat] #renames stat column value
    return out.reset_index(drop=True) #makes sure index is 0

def leader(df: pd.DataFrame, season: str) -> pd.DataFrame:
    """Return six season leaders (GP, PTS, REB, AST, STL, BLK) for `season`.
    Output columns: ['year','PLAYER','TEAM','stat','value'] (index reset to 0).
    """
    stats = ['GP', 'PTS', 'REB', 'AST', 'STL', 'BLK']
    sub = df.loc[df['year'] == season, COLS] #filter by year
    rows = []
    for i in stats:
        idx = sub[i].idxmax()                         # get row of max stat
        player = sub.at[idx, 'PLAYER']                # max stat name
        rows.append(player_stat(df, player=player, season=season, stat=i)) #combine all
    out = pd.concat(rows, ignore_index=True)
    return out[['year','PLAYER','TEAM','stat','value']] #keep only neccesary columns


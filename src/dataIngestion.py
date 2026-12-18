import pandas as pd
from nba_api.stats.endpoints import LeagueGameFinder
import time

def countGames(df):
    return len(df)

def findRegSeason(start, end):
    frames = list()
    for k in range(start, end):
        gameFinder = LeagueGameFinder(season_nullable=f"20{k}-{k + 1}", league_id_nullable='00', season_type_nullable="Regular Season")
        df = gameFinder.get_data_frames()[0]
        frames.append(df)
        print(countGames(df))
        time.sleep(0.6)
    return pd.concat(frames, ignore_index = True)

regGames2125 = findRegSeason(21,26)

regGames2125["GAME_DATE"] = pd.to_datetime(regGames2125["GAME_DATE"], format = "%Y-%m-%d")
isVersus = regGames2125["MATCHUP"].str.contains("vs.", regex = False)
nonDesignated = regGames2125["MATCHUP"].str.split(" @ ").str[-1] == regGames2125["TEAM_ABBREVIATION"]

regGames2125["IS_HOME"] = isVersus | nonDesignated

# print(regGames2125.head())

# Verification
# For match count per seasons should be 30 * 82 = 2460
# which works now 

# Should be true
# hasDuplicates = regGames2125["GAME_ID"].duplicated().any()
# print(hasDuplicates)

# The output shows FT_PCT has na values everything else does not
# print(regGames2125.isna().any())

# Each GAME_ID has exactly two values
# hasPair = (regGames2125["GAME_ID"].value_counts() == 2).all()
# print(f"Has exactly two game ids: {hasPair} \n")

# contians one true and one false 
# containsMatchUps = regGames2125["IS_HOME"].isin([True, False]).all() and (regGames2125.groupby("GAME_ID")["IS_HOME"].nunique() == 2).all()
# print(f"Each has exactly one true and one false: {containsMatchUps} \n")

# FT_PCT_NA = regGames2125[regGames2125["FT_PCT"].isna()]
# print(FT_PCT_NA)

regGames2125.to_parquet("data/raw_team_games.parquet")
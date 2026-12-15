import pandas as pd
from nba_api.stats.endpoints import LeagueGameFinder

def countGames(df):
    return len(df)

def findRegSeason(start, end):
    ret = pd.DataFrame();
    for k in range(start, end):
        gameFinder = LeagueGameFinder(season_nullable=f"20{k}-{k + 1}", league_id_nullable='00', season_type_nullable="Regular Season")
        df = gameFinder.get_data_frames()[0]
        # unique = df.drop_duplicates(subset=["GAME_ID"]).copy()
        ret = pd.concat([ret, df], axis = 0, ignore_index= True)
        print(countGames(df))
    return ret

regGames2125 = findRegSeason(21,26)

print(regGames2125.head())
print(regGames2125.tail())

regGames2125["GAME_DATE"] = pd.to_datetime(regGames2125["GAME_DATE"], format = "%Y-%m-%d")
regGames2125["IS_HOME"] = regGames2125["MATCHUP"].str.contains("vs.", regex = False)

print(regGames2125.head())

# Verification

# For match count per seasons should be 30 * 82 = 2460
# which works now 

# Should be true
hasDuplicates = regGames2125["GAME_ID"].duplicated().any()
print(hasDuplicates)

# The output shows FT_PCT has na values everything else does not
print(regGames2125.isna().any())

regGames2125.to_parquet("data/raw_team_games.parquet")
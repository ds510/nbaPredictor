import pandas as pd
from nba_api.stats.endpoints import LeagueGameFinder

def countGames(df):
    return len(df)

def findRegSeason(start, end):
    ret = pd.DataFrame();
    for k in range(start, end):
        gameFinder = LeagueGameFinder(season_nullable=f"20{k}-{k + 1}", league_id_nullable='00', season_type_nullable="Regular Season")
        df = gameFinder.get_data_frames()[0]
        unique = df.drop_duplicates(subset=["GAME_ID"]).copy()
        ret = pd.concat([ret, unique], axis = 0, ignore_index= True)
        print(countGames(unique))
    return ret

regGames2125 = findRegSeason(21,26)

print(regGames2125.head())
print(regGames2125.tail())

regGames2125["GAME_DATE"] = pd.to_datetime(regGames2125["GAME_DATE"], format = "%Y-%m-%d")
regGames2125["IS_HOME"] = regGames2125["MATCHUP"].str.contains("vs.", regex = False)

print(regGames2125.head())

# Verification

# For season match count, my season finder function removes the duplicate matches 
# since there is one for each team's perspective, and my countGames function returns
# an output of 1230 which is half the expected output, which is correct since 
# it removes half the perpsectives

# Should be false bc of above
hasDuplicates = regGames2125["GAME_ID"].duplicated().any()
print(hasDuplicates)

# The output shows FT_PCT has na values everything else does not
print(regGames2125.isna().any())

regGames2125.to_parquet("data/raw_team_games.parquet")
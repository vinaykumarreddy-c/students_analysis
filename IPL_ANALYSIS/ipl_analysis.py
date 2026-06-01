import pandas as pd



matches = pd.read_csv("IPL_ANALYSIS/Matches.csv")
deliveries = pd.read_csv("IPL_ANALYSIS/Deliveries.csv")


print("\n" + "=" * 70)
print("               IPL 2025 DATA ANALYSIS REPORT")
print("=" * 70)



print("\n[1] TOTAL MATCHES PLAYED")
print("-" * 40)
print(f"Total Matches : {len(matches)}")


print("\n[2] MOST SUCCESSFUL TEAM")
print("-" * 40)

top_team = matches["winner"].value_counts().head(1)

for team, wins in top_team.items():
    print(f"Team : {team}")
    print(f"Wins : {wins}")

print("\n[3] TOP WINNING TEAMS")
print("-" * 40)

top_teams = matches["winner"].value_counts().head(5)

rank = 1
for team, wins in top_teams.items():
    print(f"{rank}. {team:<10} {wins} Wins")
    rank += 1

print("\n[4] TOP PLAYER OF THE MATCH AWARDS")
print("-" * 40)

top_players = matches["player_of_match"].value_counts().head(10)

rank = 1
for player, awards in top_players.items():
    print(f"{rank}. {player:<20} {awards}")
    rank += 1


print("\n[5] MOST USED STADIUMS")
print("-" * 40)

top_stadiums = matches["venue"].value_counts().head(5)

rank = 1
for stadium, matches_count in top_stadiums.items():
    print(f"{rank}. {stadium:<30} {matches_count}")
    rank += 1


print("\n[6] TOP SIX HITTERS")
print("-" * 40)

sixes = deliveries[deliveries["batsman_runs"] == 6]

top_six_hitters = sixes["batter"].value_counts().head(10)

rank = 1
for batter, six_count in top_six_hitters.items():
    print(f"{rank}. {batter:<20} {six_count} Sixes")
    rank += 1


print("\n[7] MATCHES PLAYED BY EACH TEAM")
print("-" * 40)

teams_played = pd.concat(
    [matches["team1"], matches["team2"]]
).value_counts()

for team, count in teams_played.items():
    print(f"{team:<10} {count}")



print("\n" + "=" * 70)
print("                END OF IPL ANALYSIS REPORT")
print("=" * 70)
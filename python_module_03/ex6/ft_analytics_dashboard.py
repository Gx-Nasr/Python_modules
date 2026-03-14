print("=== Game Analytics Dashboard ===\n")

print("=== List Comprehension Examples ===")

players = {
    "alice": {"s": 2300, "a": "active"},
    "bob": {"s": 1800, "a": "active"},
    "charlie": {"s": 2150, "a": "active"},
    "diana": {"s": 2050, "a": "inactive"}
}

high_scors = [item for item in players if players[item]["s"] > 2000]
score_doubled = [players[item]["s"] * 2 for item in players]
active_players = [item for item in players if players[item]["a"] == "active"]


print(f"High scorers (>2000): {high_scors}")
print(f"Scores doubled: {score_doubled}")
print(f"Active players: {active_players}")

print()


print("=== Dict Comprehension Examples ===")

players = {
    "alice": {"s": 2300, "a": "active", "ach": 5},
    "bob": {"s": 1800, "a": "active", "ach": 3},
    "charlie": {"s": 2150, "a": "active", "ach": 7},
}

player_scores = {item: players[item]["s"] for item in players}

score_categories = {
    "high": sum(1 for item in players if players[item]["s"] > 2000),
    "medium": sum(1 for item in players if 1500 <= players[item]["s"] <= 2000),
    "low": sum(1 for item in players if players[item]["s"] < 1500)
}

achievement_counts = {item: players[item]["ach"] for item in players}

print(f"Player scores: {player_scores}")
print(f"Score categories: {score_categories}")
print(f"Achievement counts: {achievement_counts}")

print()


print("=== Set Comprehension Examples ===")

players = {

    "alice": {"s": 2300, "a": "active",
              "ach": ["first_kill", "level_10", "boss_slayer"],
              "region": "north"},

    "bob": {"s": 1800, "a": "active",
            "ach": ["first_kill", "level_5"],
            "region": "east"},

    "charlie": {"s": 2150, "a": "active",
                "ach": ["level_10", "boss_slayer"],
                "region": "central"},

    "diana": {"s": 2050, "a": "inactive",
              "ach": ["first_kill", "boss_slayer"],
              "region": "north"}

}

unique_players = {name for name in players}

unique_ach = {ach for item in players for ach in players[item]["ach"]}

active_regions = {players[item]["region"] for item in players
                  if players[item]["a"] == "active"}

print(f"Unique players: {unique_players}")
print(f"Unique achievements: {unique_ach}")
print(f"Active regions: {active_regions}")

print()

print("=== Combined Analysis ===")

total_players = len(players)
average_score = sum(players[item]['s'] for item in players) / len(players)

sc_max = 0
m_name = ""
m_ach = []
for item in players:
    if players[item]['s'] > sc_max:
        m_name = item
        sc_max = players[item]['s']
        m_ach = players[item]['ach']

print(f"Total players: {total_players}")
print(f"Total unique achievements: {len(unique_ach)}")
print(f"Average score: {average_score}")
print(f"Top performer: {m_name} ({sc_max} points, {len(m_ach)} achievements)")

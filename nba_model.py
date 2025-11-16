"""
NBA prediction model stub.

This module contains a simple function `predict` which simulates
predictions for NBA matchups. Much like the NFL stub, this
randomly pairs teams and assigns a random win probability. Each
returned record contains the team names, their codes (used for
locating logos under static/logos/nba) and the predicted winner.

When integrating a real model, replace the logic inside the
`predict` function to use your trained model and return the same
structure.
"""

import random

# List of NBA teams with display names and codes corresponding to
# ESPN's logo naming. These codes also correspond to the filenames
# stored in static/logos/nba/.
NBA_TEAMS = [
    {"name": "Atlanta Hawks", "code": "atl"},
    {"name": "Boston Celtics", "code": "bos"},
    {"name": "Brooklyn Nets", "code": "bkn"},
    {"name": "Charlotte Hornets", "code": "cha"},
    {"name": "Chicago Bulls", "code": "chi"},
    {"name": "Cleveland Cavaliers", "code": "cle"},
    {"name": "Dallas Mavericks", "code": "dal"},
    {"name": "Denver Nuggets", "code": "den"},
    {"name": "Detroit Pistons", "code": "det"},
    {"name": "Golden State Warriors", "code": "gsw"},
    {"name": "Houston Rockets", "code": "hou"},
    {"name": "Indiana Pacers", "code": "ind"},
    {"name": "Los Angeles Clippers", "code": "lac"},
    {"name": "Los Angeles Lakers", "code": "lal"},
    {"name": "Memphis Grizzlies", "code": "mem"},
    {"name": "Miami Heat", "code": "mia"},
    {"name": "Milwaukee Bucks", "code": "mil"},
    {"name": "Minnesota Timberwolves", "code": "min"},
    {"name": "New Orleans Pelicans", "code": "no"},
    {"name": "New York Knicks", "code": "nyk"},
    {"name": "Oklahoma City Thunder", "code": "okc"},
    {"name": "Orlando Magic", "code": "orl"},
    {"name": "Philadelphia 76ers", "code": "phi"},
    {"name": "Phoenix Suns", "code": "phx"},
    {"name": "Portland Trail Blazers", "code": "por"},
    {"name": "Sacramento Kings", "code": "sac"},
    {"name": "San Antonio Spurs", "code": "sa"},
    {"name": "Toronto Raptors", "code": "tor"},
    {"name": "Utah Jazz", "code": "utah"},
    {"name": "Washington Wizards", "code": "wsh"},
]


def predict(num_games: int = 5):
    """Generate random predictions for NBA matchups.

    Parameters
    ----------
    num_games : int, optional
        Number of games to simulate, by default 5.

    Returns
    -------
    list[dict]
        A list of dictionaries describing the matchup, predicted
        winner and probability.
    """
    if num_games * 2 > len(NBA_TEAMS):
        raise ValueError("Not enough teams to create the requested number of matchups.")

    games = []
    teams = NBA_TEAMS.copy()
    random.shuffle(teams)
    selected = teams[: num_games * 2]

    for i in range(num_games):
        team1 = selected[2 * i]
        team2 = selected[2 * i + 1]
        prob = random.random()
        if prob >= 0.5:
            winner = team1
            win_prob = round(prob, 2)
        else:
            winner = team2
            win_prob = round(1 - prob, 2)
        games.append(
            {
                "team1": team1["name"],
                "team1_code": team1["code"],
                "team2": team2["name"],
                "team2_code": team2["code"],
                "winner": winner["name"],
                "winner_code": winner["code"],
                "probability": win_prob,
            }
        )
    return games
"""
NFL prediction model stub.

This module defines a simple function `predict` which simulates
predictions for NFL matchups. It randomly pairs teams and assigns
a random probability to each matchup. Each returned dictionary
contains the team names, their codes (used to look up logos in
static/logos/nfl), the predicted winner and the win probability.

To integrate your own model, replace the body of the `predict`
function with calls to your trained model and return the same
structure.
"""

import random

# List of NFL teams with human readable names and the abbreviation
# used by ESPN. These codes also correspond to the logo file names
# stored in static/logos/nfl/.
NFL_TEAMS = [
    {"name": "Arizona Cardinals", "code": "ari"},
    {"name": "Atlanta Falcons", "code": "atl"},
    {"name": "Baltimore Ravens", "code": "bal"},
    {"name": "Buffalo Bills", "code": "buf"},
    {"name": "Carolina Panthers", "code": "car"},
    {"name": "Chicago Bears", "code": "chi"},
    {"name": "Cincinnati Bengals", "code": "cin"},
    {"name": "Cleveland Browns", "code": "cle"},
    {"name": "Dallas Cowboys", "code": "dal"},
    {"name": "Denver Broncos", "code": "den"},
    {"name": "Detroit Lions", "code": "det"},
    {"name": "Green Bay Packers", "code": "gb"},
    {"name": "Houston Texans", "code": "hou"},
    {"name": "Indianapolis Colts", "code": "ind"},
    {"name": "Jacksonville Jaguars", "code": "jax"},
    {"name": "Kansas City Chiefs", "code": "kc"},
    {"name": "Las Vegas Raiders", "code": "lv"},
    {"name": "Los Angeles Chargers", "code": "lac"},
    {"name": "Los Angeles Rams", "code": "lar"},
    {"name": "Miami Dolphins", "code": "mia"},
    {"name": "Minnesota Vikings", "code": "min"},
    {"name": "New England Patriots", "code": "ne"},
    {"name": "New Orleans Saints", "code": "no"},
    {"name": "New York Giants", "code": "nyg"},
    {"name": "New York Jets", "code": "nyj"},
    {"name": "Philadelphia Eagles", "code": "phi"},
    {"name": "Pittsburgh Steelers", "code": "pit"},
    {"name": "San Francisco 49ers", "code": "sf"},
    {"name": "Seattle Seahawks", "code": "sea"},
    {"name": "Tampa Bay Buccaneers", "code": "tb"},
    {"name": "Tennessee Titans", "code": "ten"},
    {"name": "Washington Commanders", "code": "wsh"},
]


def predict(num_games: int = 5):
    """Generate random predictions for NFL matchups.

    Parameters
    ----------
    num_games : int, optional
        Number of matchups to generate, by default 5.

    Returns
    -------
    list[dict]
        A list of dictionaries with keys: team1, team1_code, team2,
        team2_code, winner, winner_code, probability.
    """
    # Ensure there are enough teams for the requested number of games.
    if num_games * 2 > len(NFL_TEAMS):
        raise ValueError("Not enough teams to create the requested number of matchups.")

    games = []
    # Randomly shuffle teams and take pairs
    teams = NFL_TEAMS.copy()
    random.shuffle(teams)
    selected = teams[: num_games * 2]

    for i in range(num_games):
        team1 = selected[2 * i]
        team2 = selected[2 * i + 1]
        # Random probability for team1 to win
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
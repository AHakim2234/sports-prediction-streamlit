"""
College football prediction model stub.

This module provides a function to simulate predictions for college
football matchups. It loads a list of teams from a JSON file
(`college_teams.json`) stored alongside this module. Each entry in
the list should contain `name`, `abbrev` and `logo` fields. A
random selection of teams is paired into matchups and a random
probability assigned to the predicted winner. The logo filename
is used in the templates to display team logos.

For a real model, replace the random logic in `predict` with
predictions from your trained model, ensuring you return a list of
dictionaries with the same keys.
"""

import json
import os
import random
from typing import List, Dict

# Determine the directory of this file to locate the JSON resource.
_HERE = os.path.dirname(os.path.abspath(__file__))

# Path to the JSON file containing college football teams.
_COLLEGE_TEAMS_FILE = os.path.join(_HERE, 'college_teams.json')


def _load_teams() -> List[Dict[str, str]]:
    """Load college football team metadata from JSON.

    Returns
    -------
    list of dict
        Each entry contains `name`, `abbrev` and `logo` fields.
    """
    # The fallback list defines a handful of prominent programs. Logo files are
    # intentionally left blank so that templates will fall back to a generic
    # college football icon when specific logos are unavailable.
    fallback = [
        {"name": "Alabama", "abbrev": "ALA", "logo": ""},
        {"name": "Clemson", "abbrev": "CLEM", "logo": ""},
        {"name": "Michigan", "abbrev": "MICH", "logo": ""},
        {"name": "Ohio State", "abbrev": "OSU", "logo": ""},
        {"name": "Georgia", "abbrev": "UGA", "logo": ""},
        {"name": "Notre Dame", "abbrev": "ND", "logo": ""},
        {"name": "Texas", "abbrev": "TEX", "logo": ""},
        {"name": "Oklahoma", "abbrev": "OKLA", "logo": ""},
        {"name": "Florida State", "abbrev": "FSU", "logo": ""},
        {"name": "USC", "abbrev": "USC", "logo": ""},
    ]
    try:
        with open(_COLLEGE_TEAMS_FILE, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return fallback
            teams = json.loads(content)
            if not isinstance(teams, list):
                return fallback
            return teams
    except (FileNotFoundError, json.JSONDecodeError):
        # If the file is missing or invalid, return the fallback list.
        return fallback


def predict(num_games: int = 5):
    """Generate random predictions for college football matchups.

    Parameters
    ----------
    num_games : int, optional
        Number of games to generate, by default 5.

    Returns
    -------
    list[dict]
        A list of matchups with predicted winners and probabilities.
    """
    teams = _load_teams()
    if num_games * 2 > len(teams):
        raise ValueError("Not enough teams to create the requested number of matchups.")

    games = []
    pool = teams.copy()
    random.shuffle(pool)
    selected = pool[: num_games * 2]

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
                "team1_code": team1["abbrev"].lower(),
                "team1_logo": team1.get("logo", ""),
                "team2": team2["name"],
                "team2_code": team2["abbrev"].lower(),
                "team2_logo": team2.get("logo", ""),
                "winner": winner["name"],
                "winner_code": winner["abbrev"].lower(),
                "winner_logo": winner.get("logo", ""),
                "probability": win_prob,
            }
        )
    return games
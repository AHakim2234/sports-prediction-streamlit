"""
Streamlit application for sports prediction models.

This app provides a simple interface to generate predictions for
college football, NFL, and NBA matchups using the stub models
provided in the `models` package. Users can select the league
from a sidebar, press a button to run the corresponding model,
and view the results with team logos.

Note: The prediction functions are placeholders that return
random outcomes. Replace the logic inside the `predict` functions
in `models/college_model.py`, `models/nfl_model.py`, and
`models/nba_model.py` with real model predictions to provide
meaningful results.
"""

import os
from pathlib import Path
import streamlit as st

# Import prediction functions from our stub models
from models.nfl_model import predict as predict_nfl
from models.nba_model import predict as predict_nba
from models.college_model import predict as predict_college


def load_logo(league: str, code: str) -> str:
    """Return a URL or local path for a team logo.

    For NFL and NBA teams, this function returns an ESPN CDN URL
    pointing to a 500x500 PNG logo. These URLs follow the pattern
    `https://a.espncdn.com/i/teamlogos/{league}/500/{code}.png`.

    For college football teams, if a specific logo file exists in
    the `static/logos/college/` directory it will be used. If not,
    the function falls back to a generic helmet icon stored
    locally. This reduces the number of files that need to be
    uploaded with the Streamlit app and leverages ESPN's CDN for
    professional league logos.

    Parameters
    ----------
    league : str
        Either "nfl", "nba", or "college".
    code : str
        Lowercase team code (e.g. "ari" for the Arizona Cardinals).

    Returns
    -------
    str
        URL or local path to the image. Remote URLs can be passed
        directly to `st.image`. Local paths should point to files
        included with the app (e.g. generic college icon).
    """
    league = league.lower()
    code = code.lower()

    # Use ESPN CDN logos for NFL and NBA teams
    if league in ("nfl", "nba"):
        return f"https://a.espncdn.com/i/teamlogos/{league}/500/{code}.png"

    # For college football, try local team-specific logos (not included
    # by default) then fall back to a generic helmet icon.
    base_dir = Path(__file__).resolve().parent
    static_dir = base_dir / "static" / "logos" / "college"
    specific = static_dir / f"{code}.png"
    if specific.exists():
        return str(specific)
    return str(static_dir / "generic.png")


def display_predictions(league: str, predictions: list) -> None:
    """Render prediction results with team names, logos and probabilities.

    Parameters
    ----------
    league : str
        One of "nfl", "nba", or "college". Used to locate logos.
    predictions : list of dict
        Each dictionary must contain at least the keys
        team1, team1_code, team2, team2_code, winner,
        winner_code and probability. College football predictions
        may also include logo fields which will be ignored here.
    """
    for game in predictions:
        col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
        # Team 1
        logo1_path = load_logo(league, game.get("team1_code"))
        col1.image(logo1_path, width=60)
        col1.write(game.get("team1"))

        # Versus text or emoji
        col2.write("VS")

        # Team 2
        logo2_path = load_logo(league, game.get("team2_code"))
        col3.image(logo2_path, width=60)
        col3.write(game.get("team2"))

        # Prediction result
        winner = game.get("winner")
        prob = game.get("probability")
        col4.write(f"**Winner:** {winner}\nProb: {prob:.0%}")
        st.markdown("---")


def main() -> None:
    """Main function to build the Streamlit interface."""
    st.set_page_config(page_title="Sports Predictor", layout="wide")
    st.title("Sports Predictor")

    # Sidebar navigation
    league_name = st.sidebar.radio(
        "Select League",
        ("College Football", "NFL", "NBA"),
        help="Choose a league to run predictions for.",
    )

    # Map human-readable names to codes and functions
    league_map = {
        "College Football": ("college", predict_college),
        "NFL": ("nfl", predict_nfl),
        "NBA": ("nba", predict_nba),
    }

    league_code, predict_func = league_map[league_name]
    st.header(f"{league_name} Predictions")

    # Number of matchups to predict
    num_games = st.sidebar.slider(
        "Number of matchups", min_value=1, max_value=10, value=5
    )

    if st.button(f"Run {league_name} Model"):
        try:
            results = predict_func(num_games)
            display_predictions(league_code, results)
        except Exception as e:
            st.error(f"An error occurred while generating predictions: {e}")


if __name__ == "__main__":
    main()
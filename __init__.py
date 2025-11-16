"""
Prediction model package.

This package exposes simple functions to return predictions for
college football, NFL and NBA matchups. At the moment these
models generate randomised predictions purely for demonstration.
Replace the functions in each module with your actual model code.
"""

from .nfl_model import predict as nfl_predict
from .nba_model import predict as nba_predict
from .college_model import predict as college_predict

__all__ = [
    'nfl_predict',
    'nba_predict',
    'college_predict',
]
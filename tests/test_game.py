import pytest
from src.game import compares_input

def test_success():
    target = 59
    user_input = 59
    assert compares_input is True
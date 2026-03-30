import pytest
from pathlib import Path

ACTION_PATH = Path("/app/action.txt")

def get_action():
    assert ACTION_PATH.exists(), "action.txt not found at /app/action.txt"
    return ACTION_PATH.read_text().strip()

def test_action_file_exists():
    """Test that the output file was created."""
    assert ACTION_PATH.exists(), "action.txt was not created"

def test_action_not_empty():
    """Test that the output file is not empty."""
    action = get_action()
    assert len(action) > 0, "action.txt is empty"

def test_action_valid_format():
    """Test that the action is one of the valid formats."""
    action = get_action()
    assert (
        action == "fold" or
        action == "call" or
        action.startswith("raise ")
    ), f"Invalid action format: {action}"

def test_action_is_raise():
    """Test that a full house in late position with good pot odds results in a raise."""
    action = get_action()
    assert action.startswith("raise"), f"Expected raise for strong hand in late position, got: {action}"

def test_raise_amount_reasonable():
    """Test that the raise amount is a positive integer."""
    action = get_action()
    assert action.startswith("raise"), f"Expected raise, got: {action}"
    parts = action.split()
    assert len(parts) == 2, f"Raise action malformed: {action}"
    amount = int(parts[1])
    assert amount > 0, f"Raise amount must be positive, got: {amount}"

def test_action_not_fold():
    """Test that a strong hand is not folded."""
    action = get_action()
    assert action != "fold", "Should not fold a full house in late position"

def test_action_not_call():
    """Test that a full house in late position raises rather than just calls."""
    action = get_action()
    assert action != "call", "Should raise, not just call, with a full house in late position"

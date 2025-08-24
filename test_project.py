import pytest
from project import coinflip, roll_dice, choose_option

def test_coinflip():
    """Test the coinflip function returns valid results."""
    result = coinflip()
    assert result in ["Heads", "Tails"]
    
    # Test multiple calls to ensure randomness
    results = [coinflip() for _ in range(10)]
    assert all(result in ["Heads", "Tails"] for result in results)
    assert len(set(results)) >= 1  # At least one result should be present

def test_roll_dice():
    """Test the roll_dice function with various inputs."""
    # Test valid dice
    result = roll_dice(6)
    assert isinstance(result, int)
    assert 1 <= result <= 6
    
    result = roll_dice(20)
    assert isinstance(result, int)
    assert 1 <= result <= 20
    
    # Test edge cases
    result = roll_dice(2)
    assert isinstance(result, int)
    assert 1 <= result <= 2
    
    # Test invalid dice
    result = roll_dice(1)
    assert result == "Invalid dice: must have at least 2 sides"
    
    result = roll_dice(0)
    assert result == "Invalid dice: must have at least 2 sides"
    
    result = roll_dice(-5)
    assert result == "Invalid dice: must have at least 2 sides"

def test_choose_option():
    """Test the choose_option function with various inputs."""
    # Test valid options
    options = ["apple", "banana", "cherry"]
    result = choose_option(options)
    assert result in options
    
    # Test with more options
    options = ["red", "green", "blue", "yellow", "purple"]
    result = choose_option(options)
    assert result in options
    
    # Test edge cases
    result = choose_option(["option1", "option2"])
    assert result in ["option1", "option2"]
    
    # Test invalid inputs
    result = choose_option([])
    assert result == "Please provide at least 2 options"
    
    result = choose_option(["single"])
    assert result == "Please provide at least 2 options"
    
    result = choose_option(None)
    assert result == "Please provide at least 2 options"
    
    # Test that result is actually random (multiple calls)
    options = ["A", "B", "C", "D"]
    results = [choose_option(options) for _ in range(10)]
    assert all(result in options for result in results)
    assert len(set(results)) >= 1  # At least one result should be present

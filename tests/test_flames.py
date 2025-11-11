"""
Tests for FLAMES Engine
"""
import pytest
from game_engine.flames import FlamesEngine


def test_flames_calculation():
    """Test basic FLAMES calculation"""
    result = FlamesEngine.calculate('Alice', 'Bob')

    assert 'result' in result
    assert 'emoji' in result
    assert 'name1' in result
    assert 'name2' in result
    assert result['name1'] == 'Alice'
    assert result['name2'] == 'Bob'
    assert result['result'] in ['Friends', 'Lovers', 'Affection', 'Marriage', 'Enemies', 'Soulmates']


def test_flames_with_empty_names():
    """Test FLAMES with empty names raises error"""
    with pytest.raises(ValueError):
        FlamesEngine.calculate('', 'Bob')

    with pytest.raises(ValueError):
        FlamesEngine.calculate('Alice', '')


def test_flames_analysis():
    """Test full FLAMES analysis"""
    result = FlamesEngine.analyze_names('John', 'Jane')

    assert 'compatibility_score' in result
    assert 'vibe' in result
    assert 'energy' in result
    assert 'chaos_level' in result
    assert 0 <= result['compatibility_score'] <= 100


def test_compatibility_score():
    """Test compatibility score generation"""
    score = FlamesEngine.get_compatibility_score('Soulmates')
    assert 90 <= score <= 100

    score = FlamesEngine.get_compatibility_score('Enemies')
    assert 30 <= score <= 60


def test_remove_common_letters():
    """Test letter removal logic"""
    count = FlamesEngine.remove_common_letters('test', 'best')
    assert count > 0  # Should have some remaining letters

    count = FlamesEngine.remove_common_letters('abc', 'def')
    assert count == 6  # No common letters

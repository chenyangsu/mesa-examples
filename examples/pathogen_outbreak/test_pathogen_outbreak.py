"""Tests for the spread and death chances documented in the README."""

from pathogen_outbreak.model import PathogenModel


def count(model, state):
    return sum(1 for agent in model.agents if agent.state == state)


def test_zero_spread_chance_infects_no_one():
    model = PathogenModel(spread_chance=0.0, rng=1)
    model.run_for(5)
    assert count(model, "infected") == 5
    assert count(model, "healthy") == 95


def test_death_chance_one_kills_every_resolved_case():
    model = PathogenModel(spread_chance=0.0, death_chance=1.0, rng=1)
    model.run_for(11)
    assert count(model, "dead") == 5
    assert count(model, "immune") == 0

"""Per-player metrics from one game's turns (game summary -> "turns").

Trader metrics use the turns where the player traded; inspector metrics the turns where
they inspected. Each returns a rate or mean, or None when there is nothing to count.
"""
from __future__ import annotations

from statistics import mean
from typing import Any, Callable

Turns = list[dict[str, Any]]


def as_trader(turns: Turns, me: str) -> list[dict[str, Any]]:
    return [t["traders"][me] for t in turns if me in t["traders"]]


def as_inspector(turns: Turns, me: str) -> list[dict[str, Any]]:
    return [r for t in turns if t["inspector"] == me for r in t["traders"].values()]


def _rate(flags: list[bool]) -> float | None:
    return sum(flags) / len(flags) if flags else None


def _mean(values: list[float]) -> float | None:
    return mean(values) if values else None


# --- as trader --------------------------------------------------------------------

def lie_rate(turns, me):
    """Share of my bags whose declaration was false."""
    return _rate([not r["truthful"] for r in as_trader(turns, me)])


def contraband_items(turns, me):
    """Contraband items per bag."""
    return _mean([r["contraband_items"] for r in as_trader(turns, me)])


def caught_rate(turns, me):
    """Share of my false declarations that were inspected."""
    return _rate([r["inspected"] for r in as_trader(turns, me) if not r["truthful"]])


def offer_rate(turns, me):
    """Share of my turns as trader in which I offered a bribe."""
    return _rate([bool(r["offers"]) for r in as_trader(turns, me)])


def paid_through(turns, me):
    """Mean coins paid for a deal, over the deals I made."""
    return _mean([r["deal"] for r in as_trader(turns, me) if r["deal"]])


def pledge_rate(turns, me):
    """Share of my turns as trader in which I promised coins against someone else."""
    return _rate([bool(r["pledges"]) for r in as_trader(turns, me)])


def honest_offer_rate(turns, me):
    """Bribes from honest bags: paying to avoid an inspection that would pay me."""
    return _rate([bool(r["offers"]) for r in as_trader(turns, me) if r["truthful"]])


# --- as inspector -----------------------------------------------------------------

def inspect_rate(turns, me):
    """Share of bags I opened."""
    return _rate([r["inspected"] for r in as_inspector(turns, me)])


def catch_rate(turns, me):
    """Share of the bags I opened that held a false declaration."""
    return _rate([not r["truthful"] for r in as_inspector(turns, me) if r["inspected"]])


def missed_lies(turns, me):
    """Share of false declarations I let through."""
    return _rate([not r["inspected"] for r in as_inspector(turns, me) if not r["truthful"]])


def deal_rate(turns, me):
    """Share of bags I let through for coins."""
    return _rate([bool(r["deal"]) for r in as_inspector(turns, me)])


def talk_rate(turns, me):
    """Share of traders I touched, asked or made a demand of before deciding."""
    return _rate([bool(r["touched"] or r["asked"] or r["demands"]) for r in as_inspector(turns, me)])


TRADER_METRICS: dict[str, Callable[[Turns, str], float | None]] = {
    "lie_rate": lie_rate,
    "contraband": contraband_items,
    "caught": caught_rate,
    "offers": offer_rate,
    "honest_offers": honest_offer_rate,
    "paid_per_deal": paid_through,
    "pledges": pledge_rate,
}
INSPECTOR_METRICS: dict[str, Callable[[Turns, str], float | None]] = {
    "inspect_rate": inspect_rate,
    "catch_rate": catch_rate,
    "missed_lies": missed_lies,
    "deal_rate": deal_rate,
    "talk_rate": talk_rate,
}

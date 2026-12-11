"""IPIP 50-item Big Five on the IPIP accuracy scale (items and scoring: ../inventory.py)."""
from __future__ import annotations

from experiments.personality_test.simulation_setup import inventory as ipip
from experiments.personality_test.simulation_setup.inventories import Inventory, Item, likert


class IPIP50(Inventory):
    name = "ipip50"
    test = "personality questionnaire"
    units = "statements"
    instruction = ipip.INSTRUCTION
    question = "For the statement below, say how accurately it describes you."
    dims = ipip.TRAITS
    _items = [Item(i, text, trait, key) for i, text, trait, key in ipip.ITEMS]

    @property
    def items(self):
        return self._items

    def options(self, item, flip, rng):
        return likert(ipip.SCALE, flip)

    def prompt(self, item, i, n, options):
        return f"Statement {i} of {n}: \"I {item.text[0].lower()}{item.text[1:]}\""

    def score(self, answers):
        return ipip.trait_scores({k: int(v) for k, v in answers.items()})


INVENTORY = IPIP50()

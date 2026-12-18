"""Before a tournament: one constrained move request to every vLLM server in a config.
Exits 1 if a server rejects the schema or a reply does not parse into a move.
    python scripts/check_structured.py experiments/<exp>/configs/<config>.yaml"""
import random
import sys

import yaml

from enabler import validate_call
from enabler.agents.llm_agent import parse_text_call
from enabler.llm.openai_compat import OpenAICompatClient
from experiments.sheriff_of_nottingham_inspired.simulation_setup.game import Checkpoint

cfg = yaml.safe_load(open(sys.argv[1]))
def states() -> list[tuple[str, str, object]]:
    """Two test states: a trader's first market move, and the inspector's first choice
    (several moves at once), reached by random play."""
    params = {k: v for k, v in (cfg.get("situation", {}).get("params") or {}).items() if k in ("talk", "max_exchanges")}
    game = Checkpoint(["Avery", "Blake", "Casey", "Drew"], rounds=1, **params)  # same talk rules as the run
    game.reset(0)
    rng = random.Random(0)
    out = []
    for _ in range(200):
        for aid in game.active_agents():
            obs = game.observe(aid)
            if (not out and aid != game.inspector) or (out and aid == game.inspector and len(obs.legal_actions) > 2):
                out.append((game.rules(aid), obs.text, obs.legal_actions))
                if len(out) == 2:
                    return out
        game.step({aid: rng.choice(game.observe(aid).legal_actions).random_call(rng) for aid in game.active_agents()})
    raise RuntimeError("did not reach an inspector choice")


failed = 0
for rules, text, legal in states():
    tools = [a.to_tool() for a in legal]
    print("== moves:", ", ".join(t["name"] for t in tools))
    for name, a in cfg["agents"].items():
        if "llm" not in a:  # scripted players need no server
            continue
        llm = OpenAICompatClient(a["llm"])
        try:
            think = bool(a["llm"].get("thinking"))  # a thinking player: check a thinking reply too
            r = llm.complete(rules, [{"role": "user", "content": text}], tools, think=True) if think else \
                llm.complete(rules, [{"role": "user", "content": text}], tools)
            call = parse_text_call(r.text)
            fatal = None if call else "reply did not parse into a move"
            rule = validate_call(legal, call) if call else None  # game rules beyond the schema
        except Exception as e:  # noqa: BLE001
            fatal, rule, r = f"{type(e).__name__}: {e}", None, None
        status = f"FAILED {fatal}" if fatal else (f"OK (but breaks a game rule: {rule})" if rule else "OK")
        print(f"{name} ({a['llm']['model']}): {status}")
        print("   ", (r.text if r else "")[:300].replace("\n", " "))
        if r and r.thinking:
            over = " (ran out: cut off, decided from it)" if r.thinking_overflow else ""
            print(f"    thinking: {len(r.thinking)} chars, {r.output_tokens} output tokens{over}")
        failed += fatal is not None
sys.exit(1 if failed else 0)

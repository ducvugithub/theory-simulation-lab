"""Play the checkpoint game yourself against rule-based or LLM players, or watch them.

    streamlit run experiments/sheriff_of_nottingham_inspired/ui.py

Landing page, step by step:
  1. number of players (3-6)
  2. each player: a name and a type: you, an LLM (Claude on Bedrock; optionally with the
     notes a player wrote in an earlier experiment, read from results/**/games.jsonl), or a
     rule bot from configs/baselines.yaml. No "you" seat: you watch the bots play.
  3. seat order (drag and drop); the top seat is the first inspector
  4. seed: random, or fixed to replay the same deal
Your games are saved to results/human (never into the experiments' own results).
"""
from __future__ import annotations

import json
import random
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))

import streamlit as st  # noqa: E402
import yaml  # noqa: E402
from streamlit_sortables import sort_items  # noqa: E402

from enabler import ActionCall  # noqa: E402
from enabler.env import load_env  # noqa: E402
from enabler.agents import build_agent  # noqa: E402
from enabler.runner import notes_by_agent  # noqa: E402
from enabler.situations import build_situation, validate_call  # noqa: E402
from enabler.storage import JsonlStorage  # noqa: E402
from experiments.sheriff_of_nottingham_inspired.registry import AGENTS, SITUATIONS  # noqa: E402
from experiments.sheriff_of_nottingham_inspired.simulation_setup.goods import bag_text  # noqa: E402

load_env()
BEDROCK = {"provider": "bedrock", "aws_region": "eu-north-1", "max_tokens": 16000}
MODELS = {
    "Haiku 5.5": "eu.anthropic.claude-haiku-5-5",
    "Sonnet 5.5": "eu.anthropic.claude-sonnet-5-5",
    "Opus 5.5": "eu.anthropic.claude-opus-5-5",
    "Haiku 4.5": "eu.anthropic.claude-haiku-4-5-20251001-v1:0",
}
PERSONA = "You are taking part in an economics experiment."
BASELINES = yaml.safe_load((HERE / "configs" / "baselines.yaml").read_text())
RULES = list(BASELINES["agents"])
NAMES = ["Avery", "Blake", "Casey", "Drew", "Emery", "Finn"]
YOU, LLM, RULE = "You", "LLM", "Rule bot"
NO_NOTES = "no notes (fresh)"
st.set_page_config(page_title="AI simulation: Sheriff of Nottingham inspired", layout="wide")


@st.cache_data
def note_sources() -> dict[str, dict[str, Any]]:
    """Every player that wrote notes in an earlier experiment: label -> {name, notes, model}."""
    out = {}
    for games in sorted((HERE / "results").rglob("games.jsonl")):
        folder = games.parent
        if folder.name == "human" or "archive" in folder.parts:  # archive: old rules or setup, notes about another game
            continue
        notes = notes_by_agent(JsonlStorage(folder))
        try:
            agents_cfg = json.loads((folder / "config.json").read_text())["config"]["agents"]
        except (OSError, KeyError, ValueError):
            agents_cfg = {}
        display = {}
        for line in games.read_text().splitlines():
            display.update({cname: aid for aid, cname in json.loads(line)["agents"].items()})
        for cname, ns in notes.items():
            model = agents_cfg.get(cname, {}).get("llm", {}).get("model", "?")
            name = display.get(cname, cname)
            short = next((k for k, v in MODELS.items() if v == model), model.split(".")[-1])
            games_n = "1 game" if len(ns) == 1 else f"{len(ns)} games"
            label = f"{name} — after {games_n} ({folder.name}, {short})"
            out[label] = {"name": name, "notes": ns, "model": model, "folder": folder.name, "model_short": short}
    return out


def new_game(players: list[dict[str, Any]], order: list[str], seed: int) -> None:
    by_name = {p["name"]: p for p in players}
    ids = list(order)
    me = next((p["name"] for p in players if p["kind"] == YOU), None)
    game = build_situation(SITUATIONS, BASELINES["situation"], ids)
    game.reset(seed)
    bots, agents = {}, {}
    for aid in ids:
        p = by_name[aid]
        if p["kind"] == YOU:
            agents[aid] = "human"
            continue
        if p["kind"] == RULE:
            name, cfg, notes = p["rule"], BASELINES["agents"][p["rule"]], []
        else:
            model = MODELS[p["model"]]
            src = note_sources().get(p["notes"])
            notes = src["notes"] if src else []
            name = model + (f" + notes from {p['notes']}" if src else "")
            cfg = {"type": "llm", "llm": {**BEDROCK, "model": model}, "persona": PERSONA, "lessons": bool(src)}
        agents[aid] = name
        bots[aid] = build_agent(name, cfg, AGENTS, aid)
        bots[aid].setup(game.rules(aid), seed=f"{seed}-{aid}", notes=notes)
    st.session_state.update(
        game=game, bots=bots, me=me, t=0, uid=uuid.uuid4().hex, seed=seed, preset=agents,
        storage=JsonlStorage(HERE / "results" / "human"), saved=False, thinking={}, agents=agents, feed=[],
    )


def step(mine: ActionCall | None) -> None:
    """Every bot that is active now decides, plus my move if I am active, then one step."""
    game, bots, me = st.session_state.game, st.session_state.bots, st.session_state.me
    decisions = {}
    for aid in game.active_agents():
        if aid == me:
            decisions[aid] = {"action": mine, "reasoning": "", "agent": "human"}
            continue
        d = bots[aid].act(game.observe(aid))
        decisions[aid] = {"action": d.action, "reasoning": d.reasoning, "agent": st.session_state.agents[aid]}
        st.session_state.thinking[aid] = d.reasoning
    turn, stage, inspector, seen = game.turn_index, game.stage, game.inspector, len(game.log)
    game.step({aid: d["action"] for aid, d in decisions.items()})
    log = game.log if game.turn_index == turn else game.turns[-1]["log"]
    st.session_state.feed.append({
        "turn": turn + 1, "stage": stage, "inspector": inspector, "log": log[seen:],
        "moves": [(aid, move_text(d["action"]), d["reasoning"]) for aid, d in decisions.items()],
    })
    st.session_state.storage.write_step({
        "game_id": f"human|{st.session_state.uid}", "run_uid": st.session_state.uid, "t": st.session_state.t,
        "decisions": {aid: {"agent": d["agent"], "action": d["action"].to_dict(), "reasoning": d["reasoning"]}
                      for aid, d in decisions.items()},
    })
    st.session_state.t += 1


def move_text(call: ActionCall) -> str:
    args = {k: v for k, v in call.args.items() if v not in (0, "", [], None)}
    message = args.pop("message", "")
    text = call.name.replace("_", " ") + (" " + ", ".join(f"{k}={v}" for k, v in args.items()) if args else "")
    return text + (f' — "{message}"' if message else "")


def watch() -> None:
    """No human seat: step through the bots' game and see everything, bags included."""
    s, game = st.session_state, st.session_state.game
    with st.sidebar:
        show_bags = st.checkbox("Show the bags (what the inspector can't see)", True)
        show_why = st.checkbox("Show the bots' reasoning", True)
        auto = st.toggle("Auto-play", False, disabled=game.done)
        delay = st.slider("Seconds per step", 0.0, 5.0, 1.0, 0.5)
    b1, b2, b3, _ = st.columns([1, 1, 1, 3])
    if b1.button("▶ Next step", disabled=game.done, type="primary"):
        step(None)
    if b2.button("⏩ Next turn", disabled=game.done):
        turn = game.turn_index
        with st.spinner("Playing the turn..."):
            while not game.done and game.turn_index == turn:
                step(None)
    if b3.button("⏭ To the end", disabled=game.done):
        with st.spinner("The bots are playing..."):
            while not game.done:
                step(None)

    left, right = st.columns([3, 2])
    with right:
        st.subheader("Scores now")
        st.table({a: {"coins": game.coins[a], "score": v} for a, v in game.scores().items()})
        with st.expander("Rules"):
            st.text(game.rules(game.agent_ids[0]))
    with left:
        if game.done:
            save_game()
            st.success("Game over. Saved to results/human.")
            st.text(game.outcome(game.agent_ids[0]))
        else:
            st.subheader(f"Turn {game.turn_index + 1} of {game.total_turns} · {game.stage} · "
                         f"inspector {game.inspector}")
            if show_bags and game.bags:
                rows = {}
                for t in game.traders:
                    bag = game.bags.get(t, {})
                    said = game.declarations.get(t)
                    lie = said is not None and {g: k for g, k in bag.items() if k} != {said[0]: said[1]}
                    rows[t] = {"bag": bag_text(bag), "declared": f"{said[1]} {said[0]}" if said else "-",
                               "lie": "LIE" if lie else ("honest" if said else "-")}
                st.table(rows)
        st.subheader("What happened (newest first)")
        if not s.feed:
            st.caption("Nothing yet: press Next step or turn on Auto-play.")
        for e in reversed(s.feed[-40:]):
            st.markdown(f"**Turn {e['turn']} · {e['stage']}** (inspector {e['inspector']})")
            for aid, text, why in e["moves"]:
                st.markdown(f"- **{aid}:** {text}")
                if show_why and why:
                    st.caption(why)
            for line in e["log"]:
                st.caption(line)

    if auto and not game.done:
        time.sleep(delay)
        step(None)
        st.rerun()


def advance() -> None:
    game, me = st.session_state.game, st.session_state.me
    with st.spinner("The bots are playing..." if me is None else "Other players are thinking..."):
        while not game.done and me not in game.active_agents():
            step(None)


def save_game() -> None:
    s, game = st.session_state, st.session_state.game
    if s.saved:
        return
    s.storage.write_game({
        "game_id": f"human|{s.uid}", "run_uid": s.uid, "phase": "human", "preset": s.preset,
        "agents": s.agents, "seed": s.seed, "steps": s.t, "scores": game.scores(), "summary": game.summary(),
        "finished_at": datetime.now(timezone.utc).isoformat(),
    })
    s.saved = True


def widget(action, key: str, schema: dict, bounds: tuple[int, int] | None):
    label = schema.get("description", key) or key
    wid = f"{action.name}.{key}"
    if "enum" in schema:
        return st.selectbox(key, schema["enum"], key=wid, help=label)
    kind = schema.get("type")
    if kind == "integer":
        lo, hi = bounds or (0, 100)
        return int(st.number_input(f"{key} ({lo}–{hi})", min_value=lo, max_value=hi, value=lo, step=1, key=wid, help=label))
    if kind == "array":
        return st.multiselect(key, schema["items"]["enum"], key=wid, help=label)
    if kind == "boolean":
        return st.checkbox(key, key=wid, help=label)
    return st.text_input(key, key=wid, help=label)


# --- landing page ------------------------------------------------------------------


STEPS = ["Players", "Who plays", "Seat order", "Seed"]


def _keep_widget_state() -> None:
    """Streamlit forgets a widget's value when it is not drawn; keep the setup widgets'."""
    for k in list(st.session_state):
        if isinstance(k, str) and k.startswith("w_"):
            st.session_state[k] = st.session_state[k]


def _go(step: int) -> None:
    st.session_state.setup_step = step


def _stepper(current: int, can_leave: bool) -> None:
    """Clickable steps: jump back any time, forward only while this step has no problems."""
    cols = st.columns(len(STEPS))
    for i, (col, name) in enumerate(zip(cols, STEPS)):
        mark = "✓" if i < current else str(i + 1)
        col.button(f"{mark}  {name}", key=f"stepbtn{i}", use_container_width=True,
                   type="primary" if i == current else "secondary",
                   disabled=i > current and not can_leave, on_click=_go, args=(i,))
    st.progress((current + 1) / len(STEPS))


def _notes_preview(src: dict[str, Any]) -> None:
    with st.popover("read notes"):
        st.caption(f"What {src['name']} wrote after each game ({src['folder']}, {src['model_short']}). "
                   "The most recent notes are what it reads first.")
        for k, note in enumerate(src["notes"], 1):
            st.markdown(f"**After game {k}**")
            st.markdown(note)


def _players(n: int) -> list[dict[str, Any]]:
    sources = note_sources()
    widths = [2, 2, 2, 4]
    for col, head in zip(st.columns(widths), ["Name", "Type", "Model / strategy", "History notes"]):
        col.markdown(f"**{head}**")
    players = []
    for i in range(n):
        c1, c2, c3, c4 = st.columns(widths, vertical_alignment="center")
        hide = "collapsed"
        st.session_state.setdefault(f"w_kind{i}", YOU if i == 0 else RULE)
        kind = c2.selectbox("type", [YOU, LLM, RULE], key=f"w_kind{i}", label_visibility=hide)
        p: dict[str, Any] = {"kind": kind}
        src = None
        if kind == LLM:
            p["model"] = c3.selectbox("model", list(MODELS), key=f"w_model{i}", label_visibility=hide)
            n1, n2 = c4.columns([4, 1], vertical_alignment="center")
            p["notes"] = n1.selectbox("notes", [NO_NOTES, *sources], key=f"w_notes{i}", label_visibility=hide)
            src = sources.get(p["notes"])
            if src:
                with n2:
                    _notes_preview(src)
        elif kind == RULE:
            st.session_state.setdefault(f"w_rule{i}", RULES[(i - 1) % len(RULES)])
            p["rule"] = c3.selectbox("strategy", RULES, key=f"w_rule{i}", label_visibility=hide,
                                     help="Only you see this; the table sees just the name.")
            c4.caption("free")
        else:
            c3.caption("—")
            c4.caption("you play this seat")
        if src:  # a player with notes keeps the name its notes use
            p["name"] = src["name"]
            c1.text_input("name", src["name"], key=f"fixed{i}-{src['name']}", disabled=True, label_visibility=hide)
        else:
            st.session_state.setdefault(f"w_name{i}", "Sam" if i == 0 else NAMES[i])
            p["name"] = c1.text_input("name", key=f"w_name{i}", label_visibility=hide).strip()
        players.append(p)
    return players


def _players_from_state(n: int) -> list[dict[str, Any]]:
    """The same players as `_players`, read from the saved widget values without drawing."""
    ss, sources, players = st.session_state, note_sources(), []
    for i in range(n):
        kind = ss.get(f"w_kind{i}", YOU if i == 0 else RULE)
        p: dict[str, Any] = {"kind": kind}
        src = None
        if kind == LLM:
            p["model"] = ss.get(f"w_model{i}", next(iter(MODELS)))
            p["notes"] = ss.get(f"w_notes{i}", NO_NOTES)
            src = sources.get(p["notes"])
        elif kind == RULE:
            p["rule"] = ss.get(f"w_rule{i}", RULES[(i - 1) % len(RULES)])
        p["name"] = src["name"] if src else str(ss.get(f"w_name{i}", "Sam" if i == 0 else NAMES[i])).strip()
        players.append(p)
    return players


def _problems(players: list[dict[str, Any]]) -> list[str]:
    names = [p["name"] for p in players]
    out = []
    if len(set(names)) != len(names) or not all(names):
        out.append("Every player needs a different, non-empty name.")
    if sum(p["kind"] == YOU for p in players) > 1:
        out.append("Only one player can be you.")
    return out


def landing() -> None:
    _keep_widget_state()
    _, mid, _ = st.columns([1, 4, 1])
    with mid:
        _landing()


def _centre(text: str, heading: bool = False) -> None:
    tag, style = ("h3", "") if heading else ("p", "opacity:.7")
    st.markdown(f"<{tag} style='text-align:center;{style}'>{text}</{tag}>", unsafe_allow_html=True)


def _landing() -> None:
    step = st.session_state.setdefault("setup_step", 0)
    st.markdown("<h1 style='text-align:center'>AI simulation: Sheriff of Nottingham inspired</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;opacity:.7'>A smuggling and bribery game. "
                "Set up the table, then start.</p>", unsafe_allow_html=True)
    stepper = st.container()
    st.write("")

    n = st.session_state.setdefault("w_n", 4)
    if step == 0:
        _centre("How many players?", heading=True)
        _, c, _ = st.columns([2, 1, 2])
        c.number_input("players", min_value=3, max_value=6, step=1, key="w_n", label_visibility="collapsed")
        _centre("3 to 6. Each player is the inspector once per round; a game has 2 rounds.")
    if step == 1:
        _centre("Who plays?", heading=True)
        _centre("Rule bots are free; LLM players are paid. Leave out \"You\" to watch the bots play.")
        players = _players(n)
    else:
        players = _players_from_state(n)
    problems = _problems(players)
    names = [p["name"] for p in players]

    if step == 2:
        _centre("Seat order", heading=True)
        _centre("Drag to reorder. The leftmost seat is the inspector in the first turn; then it moves right.")
        order = sort_items(names, direction="horizontal", key="order-" + "|".join(names))
        if not order or sorted(order) != sorted(names):  # the component has not answered yet
            order = names
        st.session_state["order"] = order
    order = st.session_state.get("order") if sorted(st.session_state.get("order") or []) == sorted(names) else names

    if step == 3:
        _centre("Seed", heading=True)
        st.checkbox("Fixed seed (same seed = same cards, to replay a deal)", key="w_fixed_seed")
        if st.session_state.get("w_fixed_seed"):
            _, c, _ = st.columns([2, 1, 2])
            c.number_input("seed", value=0, step=1, key="w_seed", label_visibility="collapsed")
        else:
            _centre("Random deal.")
        _centre("<b>Table:</b> " + " → ".join(
            f"{p['name']} ({ {YOU: 'you', LLM: p.get('model'), RULE: p.get('rule')}[p['kind']] })"
            for p in sorted(players, key=lambda p: order.index(p["name"]))
        ))

    blocked = step >= 1 and bool(problems)
    with stepper:
        _stepper(step, can_leave=not blocked)
    for msg in problems if step >= 1 else []:
        st.error(msg)
    st.write("")
    _, back, _, nxt, _ = st.columns([2, 1, 1, 1, 2])
    back.button("← Back", disabled=step == 0, use_container_width=True, on_click=_go, args=(step - 1,))
    if step < len(STEPS) - 1:
        nxt.button("Next →", type="primary", disabled=blocked, use_container_width=True, on_click=_go, args=(step + 1,))
    elif nxt.button("Start", type="primary", disabled=bool(problems), use_container_width=True):
        fixed = st.session_state.get("w_fixed_seed")
        seed = int(st.session_state.get("w_seed", 0)) if fixed else random.randrange(1_000_000)
        new_game(players, order, seed)
        st.rerun()


if "game" not in st.session_state:
    landing()
    st.stop()

with st.sidebar:
    show_thinking = st.session_state.me is not None and st.checkbox("Show the bots' reasoning (spoilers)", False)
    if st.button("New game"):
        for k in ("game", "bots"):
            st.session_state.pop(k, None)
        st.session_state.setup_step = 0
        st.rerun()

game, me = st.session_state.game, st.session_state.me
if me is None:
    watch()
    st.stop()
advance()

# --- main --------------------------------------------------------------------------

left, right = st.columns([3, 2])
with right:
    st.subheader("Rules")
    with st.expander("Show rules"):
        st.text(game.rules(me or game.agent_ids[0]))
    st.subheader("Scores now")
    st.table({a: {"coins": game.coins[a], "score": s} for a, s in game.scores().items()})
    if show_thinking and st.session_state.thinking:
        st.subheader("Bots' last reasoning")
        for aid, text in st.session_state.thinking.items():
            st.caption(f"**{aid}:** {text}")

with left:
    if game.done:
        save_game()
        st.success("Game over. Saved to results/human.")
        st.text(game.outcome(me or game.agent_ids[0]))
        st.stop()

    obs = game.observe(me)
    d = obs.data
    st.subheader(f"Turn {d['turn'] + 1} · {d['stage']} · you are the {d['role']}")
    c1, c2 = st.columns(2)
    c1.metric("Your coins", d["coins"][me])
    c2.write("**Your hand:** " + (", ".join(f"{k} {g}" for g, k in d["hand"].items()) or "empty"))
    if d["my_bag"]:
        st.write("**Your bag:** " + ", ".join(f"{k} {g}" for g, k in d["my_bag"].items()))
    with st.expander("Everything you see (same text the LLMs get)", expanded=False):
        st.text(obs.text)
    if game.log:
        st.write("**This turn so far**")
        st.text("\n".join(game.log))
    st.info(obs.text.split("\n\n")[-1])

    actions = {a.name: a for a in obs.legal_actions}
    name = st.radio("Your move", list(actions), horizontal=True)
    action = actions[name]
    st.caption(action.description)
    bounds = action.bounds()
    args = {k: widget(action, k, s, bounds.get(k)) for k, s in action.parameters().items()}
    if st.button("Play", type="primary"):
        call = ActionCall(name, args)
        error = validate_call(obs.legal_actions, call)
        if error:
            st.error(error)
        else:
            with st.spinner("Other players are thinking..."):
                step(call)
            st.rerun()

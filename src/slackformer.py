"""Official zero-dependency implementation of the Slackformer / Moyuformer architecture."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple


def softmax(logits: Dict[str, float]) -> Dict[str, float]:
    if not logits:
        return {}
    pos_inf_keys = [k for k, v in logits.items() if v == float("inf")]
    if pos_inf_keys:
        weight = 1.0 / len(pos_inf_keys)
        return {k: (weight if v == float("inf") else 0.0) for k, v in logits.items()}
    max_val = max(logits.values())
    if max_val == float("-inf"):
        return {k: 0.0 for k in logits}
    exps = {k: (0.0 if v == float("-inf") else math.exp(v - max_val)) for k, v in logits.items()}
    total = sum(exps.values()) or 1.0
    return {k: v / total for k, v in exps.items()}


@dataclass
class HeadSpec:
    name: str
    subspace: str
    blindspot: str


RHYTHM_HEADS: List[HeadSpec] = [
    HeadSpec("Phigros", "Non-Euclidean 360-deg judgment line tracking", "Static 'Submit Assignment' button"),
    HeadSpec("Arcaea", "3D sky-note & red/blue cross-hand arc geometry", "Bright red 'Assignment Overdue' banner"),
    HeadSpec("osu!", "200+ BPM full-screen aim & OD 10 timing (+/-19.5ms)", "23:59:59 submission window"),
    HeadSpec("osu! mania", "4K/7K vertical stream & LN decoding (25+ NPS)", "3-sentence homework prompt"),
]

HEAD_KEY_MAP: Dict[str, HeadSpec] = {
    "phigros": RHYTHM_HEADS[0],
    "arcaea": RHYTHM_HEADS[1],
    "osu": RHYTHM_HEADS[2],
    "osu_mania": RHYTHM_HEADS[3],
}

GAME_ALIASES: Dict[str, str] = {
    "phigros": "phigros",
    "arcaea": "arcaea",
    "osu": "osu",
    "osu!": "osu",
    "mania": "osu_mania",
    "osu_mania": "osu_mania",
    "osu! mania": "osu_mania",
    "osu!mania": "osu_mania",
    "osu-mania": "osu_mania",
}

_GAME_LOGIT_PARAMS: Dict[str, Tuple[float, float]] = {
    "phigros": (9.8, 6.0),
    "arcaea": (9.6, 5.9),
    "osu": (9.9, 6.1),
    "osu_mania": (9.7, 6.0),
}


def resolve_game_heads(games: Sequence[str]) -> List[Tuple[str, HeadSpec]]:
    """Resolve user-supplied rhythm game names to unique (logit_key, HeadSpec) pairs."""
    resolved: List[Tuple[str, HeadSpec]] = []
    seen = set()
    unknown: List[str] = []
    for raw in games:
        key = GAME_ALIASES.get(raw.strip().lower())
        if key is None:
            unknown.append(raw)
            continue
        if key not in seen:
            seen.add(key)
            resolved.append((key, HEAD_KEY_MAP[key]))
    if unknown:
        valid = ", ".join(["phigros", "arcaea", "osu", "mania"])
        bad = ", ".join(unknown)
        raise ValueError(f"Unknown rhythm game head(s): {bad}. Valid choices: {valid}")
    return resolved

CHOKE_EXCUSES: List[str] = [
    "my fingers were cold",
    "screen glare threw off my read",
    "global offset feels 4ms late today",
    "the desk slightly wobbled on the final jack",
    "my chair was 3mm too low",
]


class Slackformer:
    """Cognitive architecture dispensing with lecture recurrence and textbook review."""

    def __init__(self, d_k: float = 512.0, textbook_dropout: float = 0.95) -> None:
        if not math.isfinite(d_k) or d_k <= 0:
            raise ValueError(f"d_k must be a finite positive number, got {d_k!r}")
        self.d_k = d_k
        self.textbook_dropout = textbook_dropout
        self.homework_progress = 0.0
        self.lecture_comprehension = 0.0

    def compute_attention(
        self,
        hours_to_ddl: float,
        task_difficulty: float = 10.0,
        games: Optional[Sequence[str]] = None,
    ) -> Dict[str, float]:
        """Scaled Dot-Product Attention with causal future-regret masking."""
        scale = math.sqrt(self.d_k)
        # Future consequences masked to -inf whenever DDL > 2h
        hw_logit = float("-inf") if hours_to_ddl > 2.0 else 4.5 / scale
        active_keys = list(_GAME_LOGIT_PARAMS) if games is None else [k for k, _ in resolve_game_heads(games)]
        logits: Dict[str, float] = {"homework": hw_logit}
        for key in active_keys:
            num, bias = _GAME_LOGIT_PARAMS[key]
            logits[key] = num / scale + bias
        return softmax(logits)

    def warmup_step(self, head: HeadSpec) -> Tuple[float, bool, str]:
        """Simulates one 'just one quick chart before homework' iteration."""
        acc = round(random.uniform(98.60, 99.85), 2)
        choked = random.random() < 0.72
        if choked:
            excuse = random.choice(CHOKE_EXCUSES)
            return acc, True, f"1-Miss Choke ({excuse}) -> Triggering immediate retry"
        return acc, False, "Full Combo! Hands are warm -> Pushing rating instead of homework"

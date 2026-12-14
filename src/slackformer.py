"""Official zero-dependency implementation of the Slackformer / Moyuformer architecture."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Dict, List, Tuple


def softmax(logits: Dict[str, float]) -> Dict[str, float]:
    max_val = max(logits.values())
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
        self.d_k = d_k
        self.textbook_dropout = textbook_dropout
        self.homework_progress = 0.0
        self.lecture_comprehension = 0.0

    def compute_attention(self, hours_to_ddl: float, task_difficulty: float = 10.0) -> Dict[str, float]:
        """Scaled Dot-Product Attention with causal future-regret masking."""
        scale = math.sqrt(self.d_k)
        # Future consequences masked to -inf whenever DDL > 2h
        hw_logit = -18.0 * task_difficulty / scale if hours_to_ddl > 2.0 else 4.5 / scale
        logits = {
            "homework": float("-inf") if hours_to_ddl > 2.0 else hw_logit,
            "phigros": 9.8 / scale + 6.0,
            "arcaea": 9.6 / scale + 5.9,
            "osu": 9.9 / scale + 6.1,
            "osu_mania": 9.7 / scale + 6.0,
        }
        return softmax(logits)

    def warmup_step(self, head: HeadSpec) -> Tuple[float, bool, str]:
        """Simulates one 'just one quick chart before homework' iteration."""
        acc = round(random.uniform(98.60, 99.85), 2)
        choked = random.random() < 0.72
        if choked:
            excuse = random.choice(CHOKE_EXCUSES)
            return acc, True, f"1-Miss Choke ({excuse}) -> Triggering immediate retry"
        return acc, False, "Full Combo! Hands are warm -> Pushing rating instead of homework"

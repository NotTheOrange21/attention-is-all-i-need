"""Lightweight CPU-only unit tests for Slackformer / Moyuformer."""

from __future__ import annotations

import math
import random
import subprocess
import sys
import unittest
from pathlib import Path

from src.slackformer import (
    CHOKE_EXCUSES,
    RHYTHM_HEADS,
    Slackformer,
    resolve_game_heads,
    softmax,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestSoftmax(unittest.TestCase):
    def test_empty_returns_empty_dict(self) -> None:
        self.assertEqual(softmax({}), {})

    def test_probabilities_sum_to_one_and_shift_invariant(self) -> None:
        logits = {"a": 1.0, "b": 2.0, "c": 3.0}
        shifted = {k: v + 1000.0 for k, v in logits.items()}
        p1 = softmax(logits)
        p2 = softmax(shifted)
        self.assertAlmostEqual(sum(p1.values()), 1.0, places=12)
        for k in logits:
            self.assertAlmostEqual(p1[k], p2[k], places=12)

    def test_negative_infinity_is_masked_to_zero(self) -> None:
        probs = softmax({"homework": float("-inf"), "phigros": 6.0, "osu": 6.1})
        self.assertEqual(probs["homework"], 0.0)
        self.assertAlmostEqual(sum(probs.values()), 1.0, places=12)

    def test_all_negative_infinity_returns_zeros(self) -> None:
        probs = softmax({"a": float("-inf"), "b": float("-inf")})
        self.assertEqual(probs, {"a": 0.0, "b": 0.0})

    def test_positive_infinity_avoids_nan(self) -> None:
        probs_single = softmax({"a": float("inf"), "b": 1.0})
        self.assertEqual(probs_single, {"a": 1.0, "b": 0.0})

        probs_multi = softmax({"a": float("inf"), "b": 1.0, "c": float("inf")})
        self.assertEqual(probs_multi, {"a": 0.5, "b": 0.0, "c": 0.5})
        for val in probs_multi.values():
            self.assertFalse(math.isnan(val))


class TestSlackformer(unittest.TestCase):
    def test_invalid_d_k_raises(self) -> None:
        for bad in (0.0, -4.0, float("nan"), float("inf"), float("-inf")):
            with self.subTest(d_k=bad):
                with self.assertRaises(ValueError):
                    Slackformer(d_k=bad)

    def test_initial_invariants(self) -> None:
        model = Slackformer()
        self.assertEqual(model.homework_progress, 0.0)
        self.assertEqual(model.lecture_comprehension, 0.0)

    def test_attention_masks_homework_when_ddl_gt_2h(self) -> None:
        model = Slackformer(d_k=512.0)
        weights = model.compute_attention(hours_to_ddl=18.0)
        self.assertEqual(list(weights.keys()), ["homework", "phigros", "arcaea", "osu", "osu_mania"])
        self.assertEqual(weights["homework"], 0.0)
        self.assertAlmostEqual(sum(weights.values()), 1.0, places=12)
        for game in ("phigros", "arcaea", "osu", "osu_mania"):
            self.assertGreater(weights[game], 0.0)

    def test_attention_unmasks_homework_at_ddl_le_2h(self) -> None:
        model = Slackformer(d_k=512.0)
        for ddl in (2.0, 1.0, 0.1):
            with self.subTest(hours_to_ddl=ddl):
                weights = model.compute_attention(hours_to_ddl=ddl)
                self.assertAlmostEqual(sum(weights.values()), 1.0, places=12)
                self.assertGreater(weights["homework"], 0.0)
                # Paper invariant: homework attention stays suppressed below 3.2%
                self.assertLess(weights["homework"], 0.032)

    def test_attention_filters_games_and_preserves_zero_hw_when_empty(self) -> None:
        model = Slackformer(d_k=512.0)
        subset = model.compute_attention(hours_to_ddl=18.0, games=["Phigros", "mania", "phigros"])
        self.assertEqual(list(subset.keys()), ["homework", "phigros", "osu_mania"])
        self.assertEqual(subset["homework"], 0.0)
        self.assertAlmostEqual(sum(subset.values()), 1.0, places=12)

        empty = model.compute_attention(hours_to_ddl=18.0, games=[])
        self.assertEqual(empty, {"homework": 0.0})

    def test_resolve_game_heads_aliases_and_errors(self) -> None:
        resolved = resolve_game_heads(["Phigros", "OSU!", "mania", "osu_mania"])
        self.assertEqual([k for k, _ in resolved], ["phigros", "osu", "osu_mania"])
        with self.assertRaises(ValueError):
            resolve_game_heads(["phigros", "chess"])

    def test_warmup_step_branches_and_bounds(self) -> None:
        model = Slackformer()
        random.seed(404)
        saw_choke = False
        saw_fc = False
        for i in range(40):
            acc, choked, msg = model.warmup_step(RHYTHM_HEADS[i % len(RHYTHM_HEADS)])
            self.assertGreaterEqual(acc, 98.60)
            self.assertLessEqual(acc, 99.85)
            self.assertIsInstance(choked, bool)
            if choked:
                saw_choke = True
                self.assertIn("1-Miss Choke", msg)
                self.assertTrue(any(excuse in msg for excuse in CHOKE_EXCUSES))
            else:
                saw_fc = True
                self.assertIn("Full Combo!", msg)
        self.assertTrue(saw_choke)
        self.assertTrue(saw_fc)


class TestTrainCLI(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-B", *args],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_script_mode_default_behavior(self) -> None:
        res = self._run("src/train.py", "--fast", "--epochs", "3", "--games", "phigros", "arcaea", "osu", "mania", "--seed", "404")
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("homework: 0.00% | phigros: 24.98% | arcaea: 22.41% | osu: 27.73% | osu_mania: 24.87%", res.stdout)
        self.assertIn("[Phigros   ]", res.stdout)
        self.assertIn("[Arcaea    ]", res.stdout)
        self.assertIn("[osu!      ]", res.stdout)
        self.assertIn("HW Progress: 0.0%", res.stdout)

    def test_module_mode_succeeds(self) -> None:
        res = self._run("-m", "src.train", "--fast", "--epochs", "2", "--seed", "404")
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("Training finished (Halting condition never met).", res.stdout)

    def test_games_flag_filters_heads_and_weights(self) -> None:
        res = self._run("src/train.py", "--fast", "--epochs", "4", "--games", "phigros", "osu", "--seed", "404")
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("[Attention Weights] homework: 0.00% | phigros:", res.stdout)
        self.assertNotIn("arcaea:", res.stdout)
        self.assertNotIn("osu_mania:", res.stdout)
        self.assertIn("[Phigros   ]", res.stdout)
        self.assertIn("[osu!      ]", res.stdout)
        self.assertNotIn("[Arcaea    ]", res.stdout)
        self.assertNotIn("[osu! mania]", res.stdout)

    def test_ddl_under_2h_reports_nonzero_homework_weight(self) -> None:
        res = self._run("src/train.py", "--fast", "--epochs", "1", "--ddl-hours", "1.0", "--seed", "404")
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertIn("homework: 0.05%", res.stdout)

    def test_invalid_games_exits_nonzero(self) -> None:
        res = self._run("src/train.py", "--fast", "--games", "chess")
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Unknown rhythm game head(s): chess", res.stderr)

    def test_negative_epochs_exits_nonzero(self) -> None:
        res = self._run("src/train.py", "--fast", "--epochs", "-1")
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("--epochs must be non-negative", res.stderr)

    def test_homework_artifact_remains_zero_bytes(self) -> None:
        hw_path = REPO_ROOT / "homework" / "homework_final_v2_really_final.pdf"
        self.assertTrue(hw_path.is_file())
        self.assertEqual(hw_path.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()

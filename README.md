# Attention Is All I Need

<p align="center">
  <img src="https://img.shields.io/badge/arXiv-2612.00404-b31b1b.svg" alt="arXiv">
  <img src="https://img.shields.io/badge/Venue-SIGBOVIK%20%2F%20NeurIPS%20(Unsubmitted)-1E3A5F.svg" alt="Venue">
  <img src="https://img.shields.io/badge/Homework-0.0%25-red.svg" alt="Homework">
  <img src="https://img.shields.io/badge/Lecture%20Retention-0.00%25-lightgrey.svg" alt="Lecture">
  <img src="https://img.shields.io/badge/Rhythm%20Acc-99.4%25%20(1%20Miss)-brightgreen.svg" alt="Rhythm Acc">
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License">
</p>

**Official implementation and bilingual preprints for *"Attention Is All I Need: Modeling Classroom Daydreaming and Assignment Non-Completion via Multi-Head Rhythm Game Attention"* (Slackformer / Moyuformer).**

> **TL;DR**: We dispense with sustained lecture listening and textbook review entirely, relying solely on a 4-Head Rhythm Attention mechanism (**Phigros**, **Arcaea**, **osu!**, **osu! mania**) to achieve 0.00% lecture comprehension while keeping homework progress stably below 3.2% until 2 hours before the deadline.

## Paper Downloads / 论文下载

| Edition | PDF (Typeset Preprint) | DOCX (Editable) | Architecture Name |
| :--- | :---: | :---: | :--- |
| **English** | [Attention_Is_All_I_Need_EN.pdf](papers/Attention_Is_All_I_Need_EN.pdf) | [Attention_Is_All_I_Need_EN.docx](papers/Attention_Is_All_I_Need_EN.docx) | **Slackformer** |
| **中文版** | [Attention_Is_All_I_Need_ZH.pdf](papers/Attention_Is_All_I_Need_ZH.pdf) | [Attention_Is_All_I_Need_ZH.docx](papers/Attention_Is_All_I_Need_ZH.docx) | **Moyuformer（摸鱼转换器）** |

## Key Empirical Figures / 核心实验曲线

<p align="center">
  <img src="assets/fig1_lecture_decay_en.png" width="48%" alt="Lecture Decay">
  <img src="assets/fig2_ddl_panic_en.png" width="48%" alt="DDL Panic Curve">
</p>

## Quick Start / 快速复现

Zero external dependencies required (standard Python 3 only; `willpower` is intentionally omitted):

```bash
python3 src/train.py --epochs 3 --games phigros arcaea osu mania
```

To inspect our actual submitted homework artifact referenced in the Reproducibility Statement, see [`homework/homework_final_v2_really_final.pdf`](homework/homework_final_v2_really_final.pdf) (verified 0 bytes).

## Repository Structure / 仓库结构

```text
├── papers/          # Bilingual PDF & DOCX preprints (EN + ZH)
├── assets/          # 300-DPI experimental curves (EN + ZH)
├── src/             # Official Slackformer architecture & training loop simulator
├── reviews/         # OpenReview Reviewer #2 Strong Reject & Author Rebuttal
├── homework/        # Verified 0-byte unsubmitted assignment draft
├── requirements.txt # Runtime dependencies (caffeine >= 2.8x, willpower == 0.0.0)
└── CONTRIBUTING.md  # PR policy (homework reminders will be closed as wontfix)
```

## OpenReview & Rebuttal / 审稿意见

Read Reviewer #2's *Strong Reject* and our completely unrepentant rebuttal in [`reviews/openreview_rebuttal.md`](reviews/openreview_rebuttal.md).

## Citation / 引用

If this work helps you rationalize why you haven't started your problem set yet, please cite:

```bibtex
@article{author2026attention,
  title   = {Attention Is All I Need: Modeling Classroom Daydreaming and Assignment Non-Completion via Multi-Head Rhythm Game Attention},
  author  = {The Author (Me) and Left Index Finger and Right Middle Finger},
  journal = {Preprint (Unsubmitted due to 1-Miss Choke)},
  year    = {2026},
  note    = {arXiv:2612.00404}
}
```

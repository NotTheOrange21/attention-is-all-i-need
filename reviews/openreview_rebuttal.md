# OpenReview Discussion — Submission #404

## Official Review by Reviewer #2

**Rating**: `2: Strong Reject`  
**Confidence**: `5: You are absolutely certain about your assessment.`

### Summary
The paper proposes *Slackformer*, an attention-only cognitive architecture that achieves 0.00% lecture comprehension while rotating across Phigros, Arcaea, osu!, and osu! mania.

### Weaknesses
1. **Missing Baselines**: The authors only evaluate four rhythm games. What about **SDVX**, **maimai DX**, **CHUNITHM**, and **7K BMS**? Without arcade-cabinet experiments, the claims of universal procrastination lack empirical rigor.
2. **No Mod Sensitivity Analysis**: The authors report 0.0% homework completion on nomod osu! charts, but fail to verify whether enabling **HD+DT (Hidden + Double Time)** accelerates or delays assignment submission.
3. **Questionable Reproducibility**: I attempted to inspect `homework/homework_final_v2_really_final.pdf` and found a 0-byte file. Please fix this before camera-ready.
4. **Minor Typos**: On page 4, the authors claim they opened 47 browser tabs at 23:45. In my lab, standard baselines open at least 63 tabs.

---

## Author Rebuttal

We thank Reviewer #2 for their thorough and painfully accurate feedback.

- **Re: Missing Baselines (W1)**: We fully intended to conduct additional arcade experiments on maimai DX and CHUNITHM during the rebuttal period. Unfortunately, our dormitory is 2.4 km from the nearest arcade, and while preparing to leave, we got a 1-miss choke on an Arcaea chart and spent the remaining 4 hours retrying it. We will defer arcade generalization to future work.
- **Re: HD+DT Sensitivity (W2)**: Preliminary overnight experiments indicate that enabling **Double Time (DT)** increases perceived time speed by $1.5\times$, causing the 23:59:59 deadline to arrive 33% faster while keeping homework progress strictly invariant at 0.0%.
- **Re: 0-Byte Homework Artifact (W3)**: We respectfully clarify that the 0-byte file is not a broken upload—it is the exact ground-truth output of our model.
- **Re: Browser Tab Count (W4)**: We appreciate the reviewer pointing out this discrepancy and have updated our future work to scale from 47 to 64+ tabs (primarily Wikipedia articles on 19th-century European postal history).

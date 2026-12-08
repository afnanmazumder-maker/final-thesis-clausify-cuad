"""Learning-rate schedules of the final models, for slide 8 of the defence deck.

Figure 4.9 in the report (analysis/lr_schedule.py) shows the first-setup runs. The slide lists the
final runs, so this plots those instead, using the learning rates logged every 100 steps:

- presence re-run (retrain/v2_fullwindow/runs/L512/train_info.json): 24,000 windows, batch 16,
  3 epochs = 4,500 steps, peak 2e-5; epoch 2 was kept on the validation contracts
- retrained span model (retrain/span_v2/runs/chunks/ckpt/checkpoint-1496/trainer_state.json):
  11,967 chunks, batch 16, 2 epochs = 1,496 steps, peak 3e-5
- summarizer (retrain/summarizer_log_history.json): 4,000 examples, batch 8, 2 epochs = 1,000 steps,
  peak 3e-4

All three use the linear schedule with no warm-up.
"""
import json
import os

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.expanduser("~/Desktop/final project p3")
OUT = os.path.join(ROOT, "analysis", "lr_schedule_final.png")


def logged(path, key=None):
    d = json.load(open(os.path.join(ROOT, path)))
    hist = d[key] if key else d
    return [(h["step"], h["learning_rate"]) for h in hist if "learning_rate" in h]


runs = [
    ("Presence (MIL), DistilBERT", 4500, 3, 2e-5, "#4C78A8",
     logged("retrain/v2_fullwindow/runs/L512/train_info.json", "log_history"), 2),
    ("Span (QA), DistilBERT", 1496, 2, 3e-5, "#F58518",
     logged("retrain/span_v2/runs/chunks/ckpt/checkpoint-1496/trainer_state.json", "log_history"), None),
    ("Summarizer, FLAN-T5-small", 1000, 2, 3e-4, "#54A24B",
     logged("retrain/summarizer_log_history.json"), None),
]

fig, axes = plt.subplots(1, 3, figsize=(11, 3.1))
for ax, (name, total, epochs, lr, c, points, kept) in zip(axes, runs):
    steps = np.arange(total + 1)
    ax.plot(steps, lr * np.maximum(0.0, (total - steps) / total), color=c, lw=1.8)
    xs, ys = zip(*points)
    ax.plot(xs, ys, "o", ms=2.2, color=c, alpha=.8)
    for e in range(1, epochs):
        x = total * e / epochs
        ax.axvline(x, ls="--", lw=0.9, color="#888")
        ax.text(x, lr * 0.97, f" epoch {e + 1}", fontsize=7.5, color="#666", va="top")
    if kept:
        ax.text(total * kept / epochs, lr * 0.80, "kept (end of \nepoch 2) ", fontsize=7.5, color="#444", va="top", ha="right")
    ax.set_title(name, fontsize=9)
    ax.set_xlabel("optimizer step", fontsize=8.5)
    ax.set_ylabel("learning rate", fontsize=8.5)
    ax.set_xlim(0, total)
    ax.set_ylim(0, lr * 1.08)
    ax.ticklabel_format(axis="y", style="sci", scilimits=(0, 0))
    ax.tick_params(labelsize=7.5)
    ax.grid(alpha=.25, lw=.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.annotate(f"peak {lr:.0e}\n{total:,} steps", xy=(total * 0.55, lr * 0.45), fontsize=7.5, color="#555")

plt.tight_layout()
plt.savefig(OUT, dpi=200)
print("wrote", OUT)
for name, total, epochs, lr, _, points, _ in runs:
    print(f"  {name}: {total:,} steps, {epochs} epochs, peak {lr}, first logged {points[0]}, last {points[-1]}")

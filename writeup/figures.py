"""Create figures for a transparent first PLE submission writeup."""

from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
MANIFEST = ROOT / "baseline/submission-template-main/artifacts/manifest.json"
tasks = json.loads(MANIFEST.read_text(encoding="utf-8"))["tasks"]
scores = {name: task["reward"] for name, task in tasks.items()}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})


def save(name, facecolor="white"):
    plt.savefig(OUT / name, dpi=180, bbox_inches="tight", facecolor=facecolor)
    plt.close()


# Cover asset for the Kaggle Writeup media gallery.
fig, ax = plt.subplots(figsize=(12, 6.75))
fig.patch.set_facecolor("#092733")
ax.set_facecolor("#092733")
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.75)
ax.axis("off")
for x in [0.6, 1.6, 2.6, 3.6, 4.6, 5.6, 6.6, 7.6, 8.6, 9.6, 10.6, 11.6]:
    ax.plot([x, x], [0, 6.75], color="#164450", linewidth=0.7, alpha=0.65)
for y in [0.55, 1.55, 2.55, 3.55, 4.55, 5.55, 6.55]:
    ax.plot([0, 12], [y, y], color="#164450", linewidth=0.7, alpha=0.65)
ax.text(0.85, 5.85, "PHYSICAL-ENGINEERING'S LAST EXAM", color="#8bc7cc",
        fontsize=12, weight="bold", va="center")
ax.text(0.85, 4.65, "Artifact audit", color="white", fontsize=36,
        weight="bold", va="center")
ax.text(0.85, 3.85, "From delivered files to valid engineering results",
        color="#d5e7e8", fontsize=18, va="center")
ax.plot([0.85, 11.15], [3.28, 3.28], color="#ef9b5f", linewidth=3)
for i, (number, label) in enumerate([
    ("29", "public dev tasks"),
    ("25", "nonzero rewards"),
    ("4", "zero-reward investigations"),
]):
    x = 0.85 + i * 3.65
    ax.text(x, 2.12, number, color="#ef9b5f", fontsize=29, weight="bold")
    ax.text(x, 1.62, label, color="#d5e7e8", fontsize=12)
ax.text(0.85, 0.58, "Organizer Pi + Claude Opus 5.5 template  |  transparent baseline analysis",
        color="#8bc7cc", fontsize=10)
save("cover.png", facecolor="#092733")


# The architecture is the unmodified organizer template.
fig, ax = plt.subplots(figsize=(11, 3.9))
ax.set_xlim(0, 11)
ax.set_ylim(0, 4)
ax.axis("off")
boxes = [
    (0.25, 2.3, "PLE evaluator\nTask + limits"),
    (2.9, 2.3, "serve.py\nWebSocket session"),
    (5.55, 2.3, "Pi agent\nharness.py"),
    (8.2, 2.3, "Sponsored model\nClaude Opus 5.5"),
    (5.55, 0.55, "taskbridge.py\nTool relay"),
    (2.9, 0.55, "Task container\nFiles + MCP tools"),
]
for x, y, label in boxes:
    box = FancyBboxPatch(
        (x, y), 2.25, 0.95,
        boxstyle="round,pad=0.1", linewidth=1.2,
        edgecolor="#236c78", facecolor="#e9f3f5",
    )
    ax.add_patch(box)
    ax.text(x + 1.125, y + 0.475, label, ha="center", va="center")
for start, end in [
    ((2.6, 2.78), (2.9, 2.78)),
    ((5.25, 2.78), (5.55, 2.78)),
    ((7.9, 2.78), (8.2, 2.78)),
    ((6.68, 2.3), (6.68, 1.5)),
    ((5.55, 1.03), (5.25, 1.03)),
    ((4.03, 1.5), (4.03, 2.3)),
]:
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=14, color="#236c78"))
ax.set_title("Organizer-provided Pi harness architecture", loc="left", fontsize=15, weight="bold")
save("architecture.png")


# Published benchmark points are used as cost references, not as entrant-run results.
reference = [
    ("Gemini 3.8 Flash", 2.24, 0.270),
    ("Gemini 4 Hydrogen", 3.82, 0.502),
    ("Gemini 4 Argon", 5.29, 0.471),
    ("Gemini 4 Neon", 8.78, 0.563),
    ("Claude Opus 5.5", 13.29, 0.474),
    ("Gemini 4 Carbon", 13.48, 0.449),
]
fig, ax = plt.subplots(figsize=(9.5, 5.5))
for label, cost, score in reference:
    ax.scatter(cost, score, s=90, color="#236c78")
    offset = {
        "Claude Opus 5.5": (20, -2),
        "Gemini 4 Carbon": (18, -18),
    }.get(label, (5, 6))
    ax.annotate(label, (cost, score), xytext=offset, textcoords="offset points", fontsize=9)
ax.scatter(13.29, sum(scores.values()) / len(scores), s=150, marker="*", color="#d97437")
ax.annotate("Template artifact score; cost proxy", (13.29, sum(scores.values()) / len(scores)),
            xytext=(-175, 10), textcoords="offset points", fontsize=9, color="#a34b16")
ax.set(xlabel="Reference model cost per task (USD, list-price equivalent)",
       ylabel="Mean dev-set score", ylim=(0.2, 0.62), xlim=(0, 17))
ax.grid(alpha=0.2)
ax.set_title("Score versus model cost", loc="left", fontsize=15, weight="bold")
save("score-vs-cost.png")


# Classify the four zero-score cases by the files the baseline actually exported.
categories = {"Nonzero score": 0, "Zero, no deliverable file": 0, "Zero, required script present": 0}
for name, score in scores.items():
    if score > 0:
        categories["Nonzero score"] += 1
        continue
    files = list((ROOT / "baseline/submission-template-main/artifacts" / name / "files").rglob("*"))
    files = [path for path in files if path.is_file()]
    if not files:
        categories["Zero, no deliverable file"] += 1
    else:
        categories["Zero, required script present"] += 1
fig, ax = plt.subplots(figsize=(8.7, 4.2))
bars = ax.barh(list(categories), list(categories.values()), color=["#236c78", "#d97437", "#cba04e"])
ax.bar_label(bars, padding=4)
ax.set(xlabel="Number of public dev tasks", xlim=(0, 29))
ax.invert_yaxis()
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Template run outcomes, not causal diagnosis", loc="left", fontsize=15, weight="bold")
save("failure-breakdown.png")

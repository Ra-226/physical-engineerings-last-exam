# PLE Artifact Audit: Delivery Versus Correctness

This repository is our entry for Kaggle's [Physical-Engineering's Last Exam harness competition](https://www.kaggle.com/competitions/physical-engineerings-last-exam). Our contribution is an independent audit of 29 development-task artifacts: we investigated zero-reward runs, distinguished missing deliverables from submitted but unsuccessful scripts, examined an electrical-engineering case, and produced the accompanying analysis and figures. The executable harness and its development-task artifacts come unchanged from the organizers' [Pi + Claude Opus 5.5 submission template](https://github.com/physical-engineerings-last-exam/submission-template).

The historical template manifest records a mean reward of **0.491242** over 29 public dev tasks. That is not a new run or a live Kaggle score. Two zero-reward tasks exported no requested deliverable; two other zero-reward tasks submitted the required `solution.py` and need a separate engineering-validity investigation. The [Writeup and four figures](https://github.com/Ra-226/physical-engineerings-last-exam/tree/codex/writeup-assets/writeup) give the evidence and limits of these conclusions.

## Submission contents

- `submission.yaml`: `google-cloud/claude-opus-5-5`, plus pinned install and serve commands.
- `serve.py`, `harness.py`, `taskbridge.py`, `task-tools.ts`: the organizers' WebSocket Pi harness and task-container bridge.
- `artifacts/`: unpacked outputs and manifest from the organizers' 29-task dev run.
- `LICENSE`: Apache 2.0.

The official kit's `validate` and `artifacts` checks completed successfully in a private Kaggle CPU Notebook. It reported 28 usable task folders and one empty one, with a warning that these artifacts came from an earlier dev-set definition. A complete Docker-based `kit check` and a fresh dev-set run have not yet been performed for this copy. README-only edits do not change executable harness behavior; the original artifacts remain untouched.

## Design implication

The audit identifies two different engineering-agent failure modes. Checking required file paths and formats before ending a task could address missing deliverables; the two script-graded zeroes instead require an engineering-validity investigation because the required scripts were present. A harness change would need a fresh run on the same dev tasks before any score gain could be claimed.

# PLE Artifact Audit — first entry

This repository is a transparent first entry for Kaggle's [Physical-Engineering's Last Exam harness competition](https://www.kaggle.com/competitions/physical-engineerings-last-exam). The executable harness and 29 development-task artifacts come unchanged from the organizers' [Pi + Claude Opus 5.5 submission template](https://github.com/physical-engineerings-last-exam/submission-template). The contribution at this stage is an independent audit of the provided outputs and a documented plan for a measured harness revision.

The historical template manifest records a mean reward of **0.491242** over 29 public dev tasks. That is not a new run or a live Kaggle score. Two zero-reward tasks exported no requested deliverable; two other zero-reward tasks submitted the required `solution.py` and need a separate engineering-validity investigation. The [Writeup and four figures](https://github.com/Ra-226/physical-engineerings-last-exam/tree/codex/writeup-assets/writeup) give the evidence and limits of these conclusions.

## Submission contents

- `submission.yaml`: `google-cloud/claude-opus-5-5`, plus pinned install and serve commands.
- `serve.py`, `harness.py`, `taskbridge.py`, `task-tools.ts`: the organizers' WebSocket Pi harness and task-container bridge.
- `artifacts/`: unpacked outputs and manifest from the organizers' 29-task dev run.
- `LICENSE`: Apache 2.0.

The official kit's `validate` and `artifacts` checks completed successfully in a private Kaggle CPU Notebook. It reported 28 usable task folders and one empty one, with a warning that these artifacts came from an earlier dev-set definition. A complete Docker-based `kit check` and a fresh dev-set run have not yet been performed for this copy. README-only edits do not change executable harness behavior; the original artifacts remain untouched.

## Next experiment

Build a separate harness revision that creates a complete first deliverable early, reserves time to verify required paths and formats, and attempts one bounded repair when checks fail. Evaluate it on the same dev tasks before claiming a score gain or replacing this baseline. The two script-graded zeroes require a different investigation because the required script was present.

# Delivery versus correctness in Physical-Engineering's Last Exam

Commit SHA: `871497417f7d0e53ab57b29590de58c9557f7024`

Project Links repository: [Ra-226/physical-engineerings-last-exam](https://github.com/Ra-226/physical-engineerings-last-exam)

**Our finding:** zero scores in the public Pi artifacts have two different signatures: two tasks never exported the requested deliverable, while two supplied the required script but still failed. We traced the four runs against the task requirements, analyzed an electrical-engineering case, and visualized the failure breakdown and published model-cost references. File-presence checks could help the first group; the second needs engineering-validity investigation. Our executable harness and 29 development-task artifacts come unchanged from the organizers' [Pi on Claude Opus 5.5 template](https://github.com/physical-engineerings-last-exam/submission-template). The score of 0.4912 below is the historical mean recorded in that template's manifest, not a new run or an official score for this entry.

## Finding and failure analysis

The manifest records a nonzero reward on 25 of 29 tasks and zero on four. Two zero-score tasks exported no deliverable file: `foundation-strategy` stopped without its required `submission.zip`, and `solar-witness-test-package` stopped while exploring the case system without filing the requested Word document. The two data-hall routing tasks did export `solution.py`, which is exactly the deliverable path declared for them in the current `dev_set.yaml`. Their trajectories show that the scripts generated IFC files inside the task containers. Those IFC files were not supposed to be exported as artifacts for these script-graded tasks. The reason both scripts received zero needs a separate grader-level investigation; missing exported IFC files do not explain it. These are historical template outcomes, not an ablation of this entry.

The recorded domain means are civil 0.617 (9 tasks), electrical 0.482 (9), mechanical 0.448 (7), and structural 0.305 (4). We derived these from `manifest.json` and the current `dev_set.yaml`; they describe the template's old run and may shift when the organizers regrade the deliverables. The low structural mean and the two mechanical script failures identify where deeper validation is most valuable, though the 56-task hidden set has a different domain mix.

![Failure breakdown](failure-breakdown.png)

I would test a general end-of-task check in the next revision: extract the task's required deliverable paths, verify that each exists, and leave time to repair missing files. That could address the first two failures but would not explain the two script-graded zeroes. For scripts, the next experiment needs an independent engineering and grader-compatible validity check. Any score gain must be measured on a fresh dev-set run. The current baseline contains no controlled ablation.

## Harness architecture

The evaluator opens one WebSocket task session through `serve.py`. `harness.py` configures Pi with the declared model and task-specific instructions. Pi's file and shell tools cross `taskbridge.py` into the isolated task container, where it can inspect project files, run commands, and write deliverables. The agent closes the session with a summary. This is the organizers' architecture, shown here to locate where a required file may remain unwritten when the task ends.

![Architecture](architecture.png)

## Engineering reasoning case

The `lv-cable-sizing` artifact has a recorded reward of 0.9066. Its final message reports a five-file package for 32 circuits, an installed-cost calculation of $151,024.48, and a 237-row constraint register. It says the agent used the current electrical specification and one-line drawing, checked conductor and grounding sizes, voltage drop, tray fill, ambient conditions, and the cost calculation. The package contains a wire schedule, drawing, calculation workbook, design basis, and constraint register.

Two of its reported decisions illustrate the engineering burden. The agent treated branch circuits B-09 and B-17 as limiting the upstream feeder voltage-drop budgets and selected three parallel sets of 600 kcmil aluminium for F-05. It reported 348 A allowable per service-entrance conductor set after duct-bank mutual heating against 333 A demand. It also identified an unresolved interpretation: adding a 15% spare-capacity margin to feeder design currents would make three feeders undersized and cost roughly $9,000 to correct. These are the agent's own claims in the artifact, not independent engineering certification.

A licensed electrical engineer would trace each circuit to the current drawing revision, verify the adopted code and whether spare capacity belongs in design current, recalculate the limiting voltage drops and duct-bank derating, and review the final package before approving it. The agent's reported separate checker and constraint register resemble parts of that workflow. The artifact alone cannot establish that a licensed engineer reviewed the design or that its independent checker was truly independent of its assumptions. The case illustrates why a complete file package and a reproducible check matter alongside the model's reasoning text.

## Model comparison and efficiency

The figure below uses the organizers' public dev-set leaderboard as a **reference comparison** for Pi across models. Those points are published benchmark measurements, not experiments run for this entry. The star places this template's recorded score at the published Pi/Opus per-task cost of $13.29 as a cost proxy. It is not an invoice or measured cost of this particular run. The reference data suggest that model choice changes both score and cost materially. A future version should run this exact harness on at least two models and compare its own task-level outputs.

![Score versus model cost](score-vs-cost.png)

| Published Pi model pair | Mean dev score | Cost per task, USD |
| --- | ---: | ---: |
| Gemini 3.8 Flash | 0.270 | 2.24 |
| Gemini 4 Hydrogen | 0.502 | 3.82 |
| Gemini 4 Neon | 0.563 | about 8.78 |
| Claude Opus 5.5 | 0.474 | 13.29 |

These are mean dev-set results at list-price equivalent token costs. They do not measure a compute-budget sweep for this submission. As a separate retrospective check, the 29 template trajectories have a median of 76 recorded steps (range 22–160); their step count and recorded reward have a Pearson correlation of -0.35. That is descriptive, not causal: hard tasks may require more steps and still score worse. The next experiment should vary the maximum tool and model-call budget on a fixed task subset, record score and tokens, and identify where extra calls stop helping. [Public dev-set leaderboard](https://ple-bench.com/leaderboard?set=dev)

## Reproducibility and scope

The committed entry declares `google-cloud/claude-opus-5-5`. The 29 task folders and manifest came with the organizers' template. The official kit's `validate` and `artifacts` checks returned success in a Kaggle CPU Notebook. The artifact review counted 28 usable tasks and one empty task, and warned that the template artifacts were made with an earlier dev-set definition. Full `kit check` and live dev-set execution remain unverified for this copy. Our submitted work is the artifact audit, engineering case analysis, and figures alongside the credited Pi harness; it does not claim a newly measured harness score.

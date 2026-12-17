# Evaluation framework for AI development claims

Use this checklist for products, research, workflows, benchmarks, and news. A claim without context is not a useful engineering conclusion.

## Claim card

For each significant item, record:

- **Claim:** What exactly is said to improve?
- **Source and date:** Link the primary source and independent corroboration, if any.
- **Evidence type:** Demo, vendor benchmark, paper, third-party evaluation, or production report.
- **Task and baseline:** What task was measured, and what was it compared with?
- **Environment:** Model/version, tools, repository, prompts, permissions, and date tested.
- **Metric:** Success definition, sample size, uncertainty, time, cost, and human effort.
- **Limitations:** Selection bias, missing controls, cherry-picked tasks, or conflicts of interest.
- **Practical impact:** Who benefits, in which workflow, and what changes operationally?
- **Risk and reversibility:** Data exposure, destructive potential, and rollback path.
- **Conclusion:** What can reasonably be inferred—and what cannot?

## Evidence ladder

From weaker to stronger evidence (context still matters):

1. Unlinked anecdote or social post.
2. Product demo or vendor announcement.
3. Reproducible benchmark with published tasks and methodology.
4. Independent evaluation on representative tasks.
5. Longitudinal production evidence including quality, failure, cost, and review effort.

One strong source can still have narrow scope. Seek disconfirming evidence and report disagreements.

## Assessing an AI-enabled engineering workflow

Measure the whole workflow, not just model output:

- Task completion against acceptance criteria.
- Defects, regressions, and escaped incidents.
- Review time and amount of rework.
- Cycle/lead time and blocked time.
- CI pass rate and test quality.
- Total cost: model, infrastructure, human review, and maintenance.
- Developer experience and effects across different skill levels.
- Security/privacy incidents and near misses.

Establish a baseline, compare similar task classes, define a time window, and report trade-offs. Do not use lines of generated code, prompts, or agent runs as a proxy for value.

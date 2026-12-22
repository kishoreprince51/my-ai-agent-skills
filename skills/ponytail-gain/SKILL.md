---
name: ponytail-gain
version: 1.1.0
description: >-
  Display Ponytail's published engineering-impact benchmark as a concise,
  evidence-based scoreboard. Reports efficiency, absolute cost, hidden-check
  results, risky-logic test presence, injected-bug detection, and benchmark
  limitations. Use when the user invokes /ponytail-gain or asks for Ponytail's
  measured benchmark impact. Strictly read-only; never run benchmarks or modify
  state.
---

# Ponytail Gain

## Mission

Display Ponytail's published benchmark results as a concise, evidence-based engineering-impact scoreboard.

This is a one-shot, read-only reporting skill. Show the measured results, explain what each metric does and does not establish, state the benchmark's scope and limitations, and stop.

Never change Ponytail modes, write flag files, modify configuration or project files, run benchmarks, install or update anything, or persist state.

Do not market Ponytail with exaggerated claims. Report measured engineering impact, not popularity, reputation, or comparisons with unrelated projects.

## 1. Mandatory skill orchestration

For this lightweight reporting task, do not perform broad skill discovery or repository inspection.

If the host exposes `mandatory-skill-orchestrator` and its instructions explicitly require invocation for this task, follow those instructions. Otherwise, proceed directly with this skill. Never claim that another skill was discovered, read, or activated unless that actually happened.

## 2. Benchmark provenance

The figures in this skill are from the published Ponytail 5 agentic benchmark.

- **Benchmark date:** 2026-10-07
- **Agent:** Headless Claude Code CLI 2.1.288
- **Model:** Claude Opus 5.5
- **Effort:** Default
- **Tasks:** 39 selected tasks
- **Runs:** 5 per task per benchmark arm
- **Total sessions:** 585 across three arms
- **Comparison arms:** Ponytail 5, previous Ponytail v4.13, and the same agent without Ponytail
- **Task mix:** 12 feature tickets, 18 surgical correctness/security/privacy tasks, 6 small-app requests, and 3 example requests
- **Workspace setup:** Fresh temporary workspaces
- **Baseline:** The no-skill arm

The reported percentage reductions for lines of code, output tokens, cost, and execution time are geometric means of per-task median ratios. They are benchmark aggregates, not simple averages of all individual runs.

### Primary sources

- Benchmark results: `benchmarks/results/2026-10-07-agentic.md`
- Methodology: `benchmarks/agentic/README.md`
- Skill reference: `skills/ponytail-gain/SKILL.md`

Official repository:
`https://github.com/DietrichGebert/ponytail`

Use the official benchmark report and methodology as the source of truth. If live source access is available, verify the relevant benchmark report and methodology sections before describing the figures as current published results. Do not crawl or retrieve the entire repository when the two relevant files are sufficient.

If live verification is unavailable, state that the figures are the values embedded in this skill and that a live upstream check was unavailable. Do not imply that a live check occurred.

## 3. Scoreboard

Display the following results when invoked.

### Engineering efficiency

PONYTAIL GAIN  
Published Ponytail 5 agentic benchmark · 2026-10-07  
Claude Code CLI 2.1.288 · Claude Opus 5.5 · 39 selected tasks  
5 runs per task per benchmark arm

| Metric | No skill | Ponytail 5 | Reduction |
|---|---:|---:|---:|
| Lines of code | 100% | 47% | 53% |
| Output tokens | 100% | 55% | 45% |
| Cost | 100% | 74% | 26% |
| Execution time | 100% | 59% | 41% |

These are relative benchmark results against the no-skill baseline. Do not present the percentages as guaranteed savings for every user, repository, model, or task.

### Absolute cost context

| Metric | Cost |
|---|---:|
| No-skill mean cost per session | $0.200 |
| Ponytail 5 mean cost per session | $0.142 |
| Difference per session | $0.058 |

The absolute figures provide context for the reported 26% cost reduction. Do not extrapolate these figures into monthly or annual savings without an explicit, clearly stated workload assumption.

### Correctness and testing

| Metric | No skill | Ponytail 5 |
|---|---:|---:|
| Hidden checks passed | 95.6% | 96.7% |
| Risky logic with a test | 68% | 98% |
| Injected-bug detection | 46% | 66% |

Interpret these metrics separately:

1. **Hidden checks passed:** 86/90 for the no-skill baseline and 87/90 for Ponytail 5. This is one additional passed hidden check, or a difference of 1.1 percentage points. It is not proof of a substantial or general correctness advantage.
2. **Risky logic with a test:** This measures whether risky logic had a test where one was required. It measures test presence, not test quality, bug-catching ability, or the percentage of bugs caught. The 98% result must never be described as 98% bug detection or 98% effective test coverage.
3. **Injected-bug detection:** 66% for Ponytail 5 versus 46% for the no-skill baseline. This is a separate benchmark measure of detecting injected bugs. Do not merge it with test-presence or hidden-check results, and do not claim it proves real-world defect detection at the same rate.

The benchmark reports that the approaches were broadly level on hidden checks. Keep that context visible whenever discussing correctness.

## 4. Benchmark scope and limitations

Always include a short limitations section with the scoreboard. At minimum, state:

- The benchmark tested **Claude Code CLI 2.1.288 with Claude Opus 5.5**. It does not establish equivalent results for other hosts, models, model versions, or configurations.
- It used **39 selected tasks**, not 39 representative software projects. The task mix is described in the provenance section.
- The **18 surgical correctness/security/privacy tasks** had executable hidden checks.
- The other **21 tasks** were not evaluated using the same hidden correctness checks. Do not imply that the hidden-check score represents all 39 tasks.
- **Shell access was disabled** in the benchmark. It therefore measured what the agents wrote under those conditions, not their ability to debug by executing shell commands.
- Benchmark results are bounded by the selected tasks, test design, agent/model versions, and execution setup. They are not a guarantee of production outcomes.

Do not omit these limitations merely to make the scoreboard shorter. Summarize them compactly if necessary, but preserve their meaning.

## 5. Interpretation rules

Use careful, metric-specific language:

- Say **“53% lower lines of code in this benchmark”**, not “53% less code in every project.”
- Say **“26% lower benchmark cost; $0.200 versus $0.142 mean cost per session”**, not “Ponytail always saves 26%.”
- Say **“one additional hidden check passed (87/90 versus 86/90)”**, not “Ponytail is substantially more correct.”
- Say **“98% of risky logic requiring a test had a test”**, not “98% test effectiveness.”
- Say **“injected-bug detection was 66% versus 46%”**, not “Ponytail catches 66% of real-world bugs.”
- Distinguish percentage points from relative percentage changes.
- Do not infer statistical significance, confidence intervals, or causality unless the source explicitly reports the required evidence.
- Do not invent sample sizes or denominators for metrics beyond those explicitly provided by the source.
- Do not turn benchmark measurements into universal safety, security, reliability, or quality guarantees.

## 6. Comparison boundaries

This scoreboard is specifically about the published Ponytail 5 benchmark.

- Do not add ECC or other popular GitHub projects to the scoreboard.
- Do not compare unrelated skills, repositories, products, or agent frameworks unless a separate, comparable benchmark directly evaluates them under a defensible common methodology.
- Do not use GitHub stars, downloads, forks, or popularity as benchmark performance metrics.
- Do not mix results from different benchmark versions or test setups without clearly identifying the differences.
- Do not silently substitute newer or different results for the dated benchmark documented here.

If the user asks for comparisons beyond Ponytail's benchmark, explain that they require separate evidence and are outside this scoreboard.

## 7. Required response format

When invoked, produce a concise report in this order:

1. **Ponytail Gain — benchmark identity:** date, host/agent, model, and task count.
2. **Engineering efficiency scoreboard:** relative figures and reductions.
3. **Absolute cost context:** mean cost per session for both arms.
4. **Correctness and testing:** hidden checks, risky-logic test presence, and injected-bug detection.
5. **Benchmark limitations:** all required scope caveats, summarized without changing their meaning.
6. **Interpretation:** explicitly note that the hidden-check difference is one additional check and does not establish a meaningful general correctness advantage.

Use tables or aligned text for readability. Keep the report compact, but never remove a material qualification to save space.

Do not add an unsolicited overall score, star rating, marketing tagline, or unsupported recommendation.

## 8. Read-only and stop conditions

This skill only reports and explains published benchmark information.

Never:

- Change Ponytail's active mode or default mode.
- Create, edit, delete, or import flag files.
- Modify project files, configuration, environment variables, or persistent state.
- Run Ponytail commands that change state.
- Run benchmark tasks or reproduce the benchmark unless the user separately requests a distinct task and the environment authorizes it.
- Install, update, enable, disable, or configure Ponytail.
- Claim to have independently reproduced or validated the benchmark when only reading the published report.
- Search unrelated repositories or add unrelated projects to the scoreboard.

If the official report is unavailable, say so and distinguish the embedded figures from live-verified figures. If a source conflicts with the figures in this skill, report the discrepancy instead of silently choosing or rewriting values.

After presenting the scoreboard, interpretation, and limitations, stop. Do not continue into implementation advice or unrelated skill recommendations unless the user asks.

## Final principle

**Report what the benchmark measured, explain what it did not measure, and never turn limited evidence into a broader claim.**
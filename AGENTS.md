# AGENTS.md

## Project

This is a university practice project called **FCS Analyzer**.

The goal is to build a desktop application for semi-automated analysis of Flow Cytometry `.fcs` files.

The application combines:

- FCS data inspection;
- scatter plot visualization;
- manual rectangular gating;
- selected population analysis;
- later automatic clustering and noise detection.

The project is an MVP and is not intended to replace professional flow cytometry software.

---

## Source of Truth

Use the files in the repository as the primary source of context.

- `Roadmap.md` — long-term development plan.
- Current source code — actual implementation state.
- `AGENTS.md` — development rules and constraints.

Before implementing a roadmap step:

1. Read the relevant section of `Roadmap.md`.
2. Inspect the current implementation.
3. Determine what is already implemented.
4. Implement only the requested step.
5. Preserve existing working functionality.

Do not assume that an item from `Roadmap.md` is already implemented just because it is planned.

---

## Current State

**Day 27 is implemented and verified by automated tests, lint and frontend build. Overall verification is partial: manual Electron GUI/download/PNG verification and representative user FCS validation remain outstanding.**

Current functionality includes:

- FCS file loading;
- channel listing;
- event count;
- channel statistics;
- scatter plot;
- X/Y channel selection;
- rectangular gating;
- Apply Gate / Clear Gate;
- selected population detection;
- selected event data;
- population percentage;
- Min / Max / Mean / Median statistics;
- selected population histogram;
- automatic gate clearing when X/Y channels change.
- independent selected population datasets;
- session collection of saved populations with identifiers, gates and statistics;
- clustering channel selection, NaN/infinity removal and optional StandardScaler;
- complete preprocessed numerical data with original event indices and a preview.
- K-Means baseline on prepared data with labels, original event indices and cluster sizes;
- original versus colored cluster scatter comparison in original channel units;
- DBSCAN on prepared data with configurable eps/min_samples, original event indices, cluster sizes and gray noise visualization.

- DBSCAN parameter experiments across eps/min_samples with summaries and selectable scatter results;
- HDBSCAN on complete prepared data with configurable min_cluster_size/min_samples, original event indices, cluster sizes and gray noise visualization;
- paired DBSCAN/HDBSCAN comparison on identical complete prepared data, cluster/noise/size summaries and shared-axis scatter plots.
- reversible minimum population size filtering on complete clustering assignments, including a shared comparison threshold, updated noise summaries and gray filtered points; original assignments, event indices and survivor identifiers/colors are preserved.

- independent unified Python analyzer (`backend.analyzer.analyze_fcs`) with one FCS load, reused preprocessing/clustering, original and filtered assignments, preserved event mapping and original-unit cluster/noise statistics; UI integration is not part of Day 20.

Day 20 automated checks: 26 Python tests (including 5 analyzer tests and generated FCS integration), 17 frontend tests (including actual React SVG rendering), lint and build passed. Manual Electron and representative user FCS validation remain outstanding; overall verification is partial.

- independent Python CLI (`python -m backend.cli`) reusing the unified analyzer,
  with file/channel/algorithm arguments, preprocessing and filtering settings,
  strict JSON stdout, separate diagnostics and nonzero error exit codes.

Day 21 automated checks: all 30 Python tests (including 4 CLI tests with actual
subprocess runs and generated FCS analysis for all algorithms), all 17 frontend
tests, lint and frontend build passed. Sandbox restrictions required rerunning
Python and Node checks outside the sandbox. Manual Electron GUI verification and
representative user FCS validation remain outstanding; overall verification is partial.

- Node.js/main-process `runAnalysis` launches the existing unified CLI with spawn,
  passes file/channels/algorithm/settings and receives complete parsed JSON;
  process errors, exit codes and malformed output produce structured Error objects.
  Existing command bridge is preserved; new IPC/UI integration is outside Day 22.

Day 22 automated checks: all 30 Python tests, all 19 Node/frontend tests, lint
and frontend/Electron build passed. Real Node -> Python generated FCS analysis
covers all three algorithms; compiled-module launch was also checked. Sandbox
process/temp-file restrictions required rerunning affected checks outside it.
Manual Electron GUI and representative user FCS validation remain outstanding;
overall verification is partial.

- Day 23 dedicated `analyze-fcs` IPC and typed preload `analyzeFcs` method
  reuse Day 22 `runAnalysis`, validate renderer requests and return cloneable
  success/error envelopes with Python diagnostics. React can launch file analysis
  and inspect complete JSON; existing manual workflows remain available.

Day 23 automated checks: all 30 Python tests, all 23 Node/frontend tests,
lint and frontend/Electron production build passed. New tests cover compiled
preload (Electron mocked), IPC validation/diagnostics and real Python analysis
for all three algorithms. Tests do not launch an Electron window. Sandbox
process/temp-file restrictions required rerunning affected checks outside it.
Manual Electron GUI and representative user FCS validation remain outstanding;
overall verification is partial.

- Day 24 connects unified analyzer results to a validated automatic cluster viewer,
  with original-unit axes, stable cluster colors, gray noise, complete counts,
  original event tooltips and separate population inspection without recomputation.

Day 24 automated checks: all 30 Python tests, all 26 Node/React tests, lint and
frontend/Electron production build passed. Generated FCS results from all three
algorithms are checked through Python/IPC and the visualization adapter; SVG
rendering covers mappings, colors, sampling and edge cases. Manual Electron GUI
and representative user FCS validation remain outstanding; overall verification
is partial.

- Day 25 combines current/saved manual populations and automatic clusters/noise
  in a shared file-scoped workflow using existing complete datasets. Shared
  descriptors retain source, method, channels, percentage denominator and gate
  boundaries/original automatic event indices for future comparison. Manual
  records lack original indices; overlap metrics are not implemented.

Day 25 automated checks: all 30 Python tests, all 27 Node/React tests, lint
(no warnings) and frontend/Electron production build passed. Tests cover shared
rendering, original-unit statistics, independent memberships, clear/reset data
semantics and cross-file rejection. Sandbox process/temp-file restrictions
required affected checks outside the sandbox. Manual Electron GUI and
representative user FCS validation remain outstanding; overall verification
is partial.

- Day 26 extends the existing shared workflow into a Statistics panel: loaded
  file total, automatic cluster count, retained/removed counts, and one table of
  manual populations, clusters and noise with explicit percentage denominators.
  Existing complete-population Min/Max/Mean/Median are reused; empty statistics
  and missing analysis have explicit states. No new analysis calls or exports.

Day 26 automated checks: all 30 Python tests, all 28 Node/React tests, lint
without warnings and frontend/Electron production build passed. Sandbox
process/temp-file restrictions required affected checks outside the sandbox.
Manual Electron GUI and representative user FCS validation remain outstanding;
overall verification is partial.

- Day 27 exports current/saved manual and automatic population statistics as CSV,
  and complete unified clustering assignments with original event indices,
  original-unit channel values and preserved cluster/noise labels. Existing
  datasets and statistics are reused without new analysis calls. Manual,
  standalone/comparison and unified scatter views export displayed SVG samples
  as double-resolution PNG with preserved colors and gates.

Day 27 automated checks: all 30 Python tests, all 32 Node/React tests, lint
without warnings and frontend/Electron production build passed. New export tests
cover CSV escaping, complete mappings beyond sampling, noise, original units,
missing statistics and mocked PNG canvas/resource handling. Sandbox restrictions
required affected checks outside it. Actual Electron downloads/PNG rendering and
representative user FCS validation remain outstanding; verification is partial.

**Next roadmap step: Day 28 - Testing on Multiple FCS Files (only when requested).**

The roadmap is currently in README.md; Roadmap.md is absent.

Do not implement future clustering stages unless explicitly requested.

The Current State section is a snapshot, not guaranteed to be up to date. Always verify the actual implementation before relying on it. Update the Current State section only after the requested roadmap day has been implemented and verified.

---

## Architecture

Current architecture:

```text
React + TypeScript
        ↓
Electron
        ↓
Node.js
        ↓
Python
        ↓
FlowKit / Pandas / NumPy
```

Planned architecture additionally includes:

```text
scikit-learn / HDBSCAN
        ↓
automatic clustering
        ↓
JSON
        ↓
React visualization
```

Keep Python analysis sufficiently independent from the UI.

Do not introduce a database, HTTP server, cloud infrastructure, Docker, authentication, or other unnecessary architecture.

---

## Important Project Rules

### 1. Work incrementally

Implement roadmap tasks step by step.

Preferred workflow:

```text
Inspect
  ↓
Implement small change
  ↓
Build / test
  ↓
Verify
  ↓
Continue
```

Do not implement several future roadmap days at once.

### 2. Preserve existing functionality

Avoid unnecessary rewrites or architectural changes.

Reuse existing code when possible.

Do not replace working functionality without a clear reason.

### 3. Manual gating is intentional

Rectangular gating is an important part of the project's semi-automated workflow.

Do not remove or replace manual gating when automatic clustering is introduced.

The long-term application should support both:

```text
Manual Gate
     ↓
Selected Population
```

and:

```text
Automatic Clustering
     ↓
Detected Populations + Noise
```

### 4. Clustering comes later

The planned automatic analysis sequence is:

```text
Preprocessing
    ↓
K-Means
    ↓
DBSCAN
    ↓
DBSCAN experiments
    ↓
HDBSCAN
    ↓
Comparison
    ↓
Small-cluster filtering
```

Do not introduce clustering into the current Day 11 work unless explicitly requested.

### 5. Small-cluster filtering is postponed

Filtering tiny clusters is a planned feature, but it should only be implemented during the later clustering stages.

Do not add it to the current manual-gating workflow.

---

## Code Rules

### TypeScript

- Keep types and interfaces consistent with backend JSON.
- Avoid `any` unless necessary.
- Do not suppress TypeScript errors.
- Preserve existing state and component structure unless a change is required.

After frontend changes, run:

```powershell
npm run build
```

### Python

- Keep the analysis code readable and independently testable.
- Return structured data.
- Handle empty datasets safely.
- Validate important inputs.
- Do not silently hide errors.

When changing Python output structures, update the corresponding TypeScript types and frontend handling.

---

## FCS Data

FCS files are currently processed using **FlowKit**.

Selected populations contain complete event information and should remain available for further analysis.

Keep the distinction between:

- scatter points used for visualization;
- complete selected events used for analysis.

Do not unnecessarily reload or recompute data that is already available.

---

## Scientific Interpretation

Automatically detected clusters are mathematical groups, not automatically biologically validated populations.

Use terminology such as:

- detected cluster;
- detected population;
- selected population;
- noise;
- outlier.

Do not claim that an algorithmically detected cluster is biologically correct without appropriate validation.

---

## Git

Prefer small, focused commits.

Use descriptive commit messages such as:

```text
Complete Day 11 selected population dataset
```

Before committing:

```powershell
git status
```

Do not rewrite Git history unless explicitly requested.

Do not create Git commits, push changes, or modify Git history unless explicitly requested by the user.

---

## Definition of Done

A roadmap day is considered complete only when:

1. All requested tasks are implemented or explicitly identified as already implemented.
2. Relevant tests pass.
3. The frontend build succeeds if frontend code was changed.
4. Existing related functionality remains working.
5. No unrelated roadmap features were introduced.
6. Any limitations or unverified behavior are clearly reported.

If verification is incomplete, report the day as partially completed.

Do not mark a roadmap day as complete solely because the code compiles.

## When Implementing a Roadmap Day

Before coding:

1. Read the relevant section of `Roadmap.md`.
2. Inspect the existing code.
3. Identify what is already implemented.

Then:

1. Explain the current step.
2. Make the smallest necessary change.
3. Run the appropriate build/test.
4. Fix errors.
5. Verify existing functionality.
6. Move to the next step only after the current one works.

Do not skip directly to later roadmap stages.

# FCS Analyzer

A university practice project: a desktop MVP for semi-automated analysis of flow
cytometry `.fcs` files using manual gating and automatic clustering.

## Current Status

Day 27 (Export CSV / PNG) is implemented. Automated verification and remaining
manual checks are documented in the Day 27 section below.

Overall verification remains partial: manual Electron GUI checks and validation
with representative user FCS files are still outstanding.

Available functionality includes:

- FCS loading, channel selection, event counts and channel statistics;
- scatter plots, rectangular gating, complete selected population datasets,
  session-scoped saved populations and selected population histograms;
- preprocessing with invalid-row removal, optional StandardScaler and preserved
  original event indices;
- K-Means, DBSCAN, DBSCAN parameter experiments, HDBSCAN, paired density-based
  comparison and reversible minimum population size filtering;
- an independent Python analyzer and CLI, connected to React through
  Node.js/Electron IPC;
- automatic cluster/noise visualization and a shared Statistics panel for
  current/saved manual populations, clusters and noise, including counts,
  percentages and Min/Max/Mean/Median in original channel units.

Manual population percentages use all file events; automatic percentages use
events retained after preprocessing. Invalid rows removed during preprocessing
are reported separately from noise. Manual populations may overlap and their
counts must not be added. Event overlap comparison is not implemented.
Saved populations are held in the current file session, not persisted to disk.
Detected clusters require biological validation.

**Day 28 testing is partially completed:** real-file observations and reproducible
checks are recorded in [Day 28 verification](#day-28-verification-2026-12-01).
The recorded manual gating failures have been corrected; interactive Electron
validation and representative user-file validation remain outstanding.
Days 29–30 remain planned; no later roadmap functionality has been added.
The roadmap below is maintained in this README; there is no separate Roadmap.md.

## Architecture and Local Development

```text
React + TypeScript → Electron IPC → Node.js → Python → JSON → React
```

Source code is organized in `frontend/src` (UI), `frontend/electron` (desktop
bridge), `backend` (FCS processing, preprocessing, clustering and analyzer),
`frontend/tests` and `backend/tests`.

The current Electron launcher expects a Windows Python environment at
`venv/Scripts/python.exe` in the repository root and loads the Vite development
server at `http://localhost:5173`. With the project dependencies installed,
start these commands in two separate PowerShell terminals from the repository root:

```powershell
cd frontend
npm run dev
```

```powershell
cd frontend
npm run electron
```

`npm run electron` builds the frontend/Electron code before opening the window;
the Vite server must remain running. A production build alone does not provide
a packaged desktop application.

To run automated checks, use the repository root for Python:

```powershell
.\venv\Scripts\python.exe -m unittest discover -s backend/tests -v
```

Then run the frontend checks from `frontend`. Build first because IPC tests
import compiled Electron modules:

```powershell
npm run build
npm test
npm run lint
```

Before considering Day 26 fully verified, open representative FCS data in
Electron, apply/save/clear gates, run all three algorithms, inspect cluster/noise
views and statistics, change channels/settings, and open another file to check
session resets. Confirm counts agree across the existing views.

## Project Goal

The goal of the project is to build a desktop application for semi-automated analysis of Flow Cytometry `.fcs` files.

The application should help a user analyze flow cytometry event data by:

- loading an `.fcs` file;
- reading available channels and events;
- selecting channels for analysis;
- visualizing event distributions using scatter plots and histograms;
- manually selecting cell populations using rectangular gates;
- calculating statistics for selected populations;
- analyzing selected populations as separate datasets;
- preprocessing data for automated analysis;
- detecting dense groups of events using clustering algorithms;
- identifying events that do not belong to sufficiently dense groups as noise/outliers;
- comparing manually selected populations with automatically detected populations;
- displaying statistics for populations and noise;
- exporting analysis results.

The intended workflow is:

```text
FCS file
   ↓
FCS parsing
   ↓
Channel selection
   ↓
Visualization
   ↓
Manual gating
   ↓
Selected population
   ↓
Population analysis
   ↓
Data preprocessing
   ↓
Automatic clustering
   ↓
Population / noise detection
   ↓
Comparison and statistics
   ↓
Visualization
   ↓
Export
```

The application is intended as a realistic MVP rather than a complete replacement for professional flow cytometry software such as FlowJo or FCS Express.

The project follows a semi-automated approach: the user can manually define a population using gating and use automatic clustering as an additional method for population and noise detection.

The application should not claim that every mathematically detected cluster necessarily represents a biologically correct population.

---

# Roadmap

## Day 1 — Python Project Setup

**Goal**

Create the Python environment and install the libraries required for FCS data processing and analysis.

**Tasks**

- Create the Python virtual environment.
- Install the required Python libraries.
- Establish the initial Python project structure.
- Verify that the Python environment works.
- Prepare the project for FCS data processing.

**Expected Result**

A working Python environment capable of processing FCS data.

---

## Day 2 — React + TypeScript Project Setup

**Goal**

Create the frontend application using React and TypeScript.

**Tasks**

- Create the React project using Vite.
- Configure TypeScript.
- Verify that Node.js and npm work correctly.
- Start the React development application.
- Establish the initial frontend structure.

**Expected Result**

A working React + TypeScript application.

---

## Day 3 — Electron Setup

**Goal**

Turn the React application into a desktop application using Electron.

**Tasks**

- Install Electron.
- Create the Electron main process.
- Create the Electron preload script.
- Connect Electron with the React frontend.
- Verify that the application runs as a desktop window.

**Expected Result**

The React application runs inside an Electron desktop application.

---

## Day 4 — FCS File Reader

**Goal**

Make Python capable of reading Flow Cytometry `.fcs` files.

**Tasks**

- Implement FCS file loading using FlowKit.
- Read event data from an `.fcs` file.
- Access available channel information.
- Verify that real FCS data can be loaded.

**Expected Result**

Python can successfully open an `.fcs` file and provide its event data and channel information.

---

## Day 5 — Channel Listing and Statistics

**Goal**

Inspect the contents of an FCS file and obtain basic statistics.

**Tasks**

- List all available channels.
- Access channel names and event values.
- Calculate basic statistics.
- Determine the number of events.
- Prepare the information required for channel selection.

**Expected Result**

The application can report available channels, event count, and basic channel statistics.

---

## Day 6 — Initial Scatter Plot

**Goal**

Visualize FCS events using two selected channels.

**Tasks**

- Select two FCS channels.
- Create a scatter plot.
- Display events as individual points.
- Add basic axis information.
- Allow the user to inspect the distribution of events.

**Expected Result**

A working scatter plot showing the distribution of FCS events.

---

## Day 7 — Interactive Channel Selection

**Goal**

Allow the user to select the channels used for visualization.

**Tasks**

- Add X-axis channel selection.
- Add Y-axis channel selection.
- Reload scatter data when channels change.
- Connect channel selection with the FCS data.
- Prepare the scatter plot for interactive analysis.

**Expected Result**

The user can freely select the X and Y channels used in the scatter plot.

---

## Day 8 — Python FCS Integration

**Goal**

Establish a reliable Python-side interface for retrieving FCS data required by the frontend.

**Tasks**

- Implement structured FCS data responses.
- Return channel information.
- Return event counts.
- Return channel statistics.
- Return scatter plot data.
- Establish JSON-based communication structures.

**Expected Result**

The Python side can provide structured FCS information and scatter data to the application.

---

## Day 9 — Rectangular Gating

**Goal**

Allow the user to manually select a population on the scatter plot.

**Tasks**

- Implement rectangular gate drawing.
- Allow the user to define X and Y boundaries.
- Add an **Apply Gate** action.
- Add a **Clear Gate** action.
- Determine which events are inside the gate.
- Calculate the number and percentage of selected events.

**Expected Result**

The user can manually select a population of events using a rectangular gate.

---

## Day 10 — Selected Population Analysis

**Goal**

Perform an initial quantitative analysis of the population selected with a gate.

**Tasks**

- Highlight events inside the gate.
- Store the selected population.
- Store complete selected event data.
- Display gate boundaries.
- Calculate Min / Max / Mean / Median for selected channels.
- Display population statistics in a table.
- Generate a histogram for the selected population.
- Allow the user to select the histogram channel.
- Automatically clear the gate when X/Y channels are changed.

**Expected Result**

The application can select a population and perform basic quantitative analysis of that population.

---

## Day 11 — Selected Population as a Separate Dataset

**Goal**

Treat the population selected through a gate as an independent dataset for further analysis.

**Tasks**

- Preserve selected events independently from the original scatter data.
- Create a clear data structure for selected populations.
- Allow further analysis to operate on selected events.
- Verify that statistics and distributions are calculated only from the selected population.
- Prepare the data structure for future population comparison.

**Expected Result**

A gated population can be treated as an independent dataset for subsequent analysis.

---

## Day 12 — Population Management and Comparison Foundation

**Goal**

Prepare the application for working with multiple selected populations.

**Tasks**

- Preserve gate information.
- Preserve population statistics.
- Define a structure for multiple populations.
- Prepare population identifiers.
- Prepare the architecture for comparing different selected populations.

**Expected Result**

The application has a foundation for working with and comparing multiple populations.

---

## Day 13 — Data Preprocessing

**Goal**

Prepare FCS data for automated clustering.

**Tasks**

- Select clustering channels.
- Remove invalid `NaN` values.
- Remove infinite values.
- Prepare numerical data.
- Preserve the relationship between processed data and original events.
- Apply `StandardScaler` where appropriate.

**Expected Result**

A clean and normalized dataset ready for automated clustering.

---

## Day 14 — K-Means Baseline

**Goal**

Create an initial automated clustering baseline.

**Tasks**

- Apply K-Means to the preprocessed data.
- Assign cluster labels to events.
- Visualize the resulting clusters.
- Compare the result with the original scatter plot.
- Use K-Means as a baseline for density-based algorithms.

**Expected Result**

The project has a working automated clustering baseline.

---

## Day 15 — DBSCAN

**Goal**

Introduce density-based clustering.

**Tasks**

- Implement DBSCAN using `scikit-learn`.
- Apply DBSCAN to the preprocessed data.
- Obtain cluster labels.
- Identify DBSCAN noise.
- Visualize the resulting populations.

**Expected Result**

DBSCAN can automatically identify dense groups of events and mark events outside those groups as noise.

---

## Day 16 — DBSCAN Parameter Experiments

**Goal**

Understand how DBSCAN parameters affect population detection.

**Tasks**

Test different values of `eps`, including:

```text
0.1
0.2
0.3
0.5
0.7
```

Study:

- excessive noise;
- very small clusters;
- merging of separate populations;
- formation of a single large cluster;
- influence of `min_samples`.

**Expected Result**

A practical understanding of how DBSCAN parameters affect FCS population detection.

---

## Day 17 — HDBSCAN

**Goal**

Test HDBSCAN as an alternative density-based clustering algorithm.

**Tasks**

- Install and configure HDBSCAN.
- Apply HDBSCAN to preprocessed FCS data.
- Obtain cluster labels.
- Identify noise/outlier events.
- Visualize the resulting populations.

**Expected Result**

A working HDBSCAN implementation capable of detecting dense populations and noise.

---

## Day 18 — DBSCAN vs HDBSCAN

**Goal**

Compare the two density-based clustering approaches.

**Tasks**

- Run DBSCAN on the same dataset.
- Run HDBSCAN on the same dataset.
- Compare the number of clusters.
- Compare the amount of noise.
- Compare population sizes.
- Compare visual structures.
- Identify which behavior is more useful for the MVP.

**Expected Result**

A practical understanding of the differences between DBSCAN and HDBSCAN for FCS data.

---

## Day 19 — Small Cluster Filtering

**Goal**

Prevent insignificant small clusters from being treated as meaningful populations.

**Tasks**

- Calculate the number of events in each cluster.
- Define a minimum population size.
- Identify very small clusters.
- Treat sufficiently small groups as noise/outliers where appropriate.
- Verify the effect on the visualization.

**Expected Result**

The clustering result is cleaned from insignificant tiny groups.

---

## Day 20 — Unified Python Analyzer

**Goal**

Combine FCS processing and automated clustering into one analysis pipeline.

**Tasks**

Create a unified analyzer performing:

```text
FCS loading
    ↓
Channel selection
    ↓
Data cleaning
    ↓
Scaling / preprocessing
    ↓
Clustering
    ↓
Noise detection
    ↓
Small-cluster filtering
    ↓
Statistics
```

The analyzer should produce structured results suitable for communication with the application.

**Expected Result**

A single Python analysis pipeline capable of taking FCS data and producing clustering results and statistics.

---

## Day 21 — Python CLI

**Goal**

Make the Python analyzer executable independently.

**Tasks**

- Define command-line input for an `.fcs` file.
- Pass analysis parameters to the analyzer.
- Allow channel selection.
- Allow clustering parameters to be specified.
- Return machine-readable results.
- Prepare the analyzer to be called by Node.js.

**Expected Result**

The Python analyzer can run independently from the terminal and return structured analysis results.

---

## Day 22 — Node.js Launches Python

**Goal**

Connect the Node.js/Electron side with the Python analyzer.

**Tasks**

- Use Node.js `child_process.spawn()`.
- Launch Python from Electron/Node.js.
- Pass the FCS file and analysis parameters.
- Receive Python output.
- Handle Python errors and exit codes.

**Expected Result**

Electron/Node.js can start the Python analyzer and receive its result.

---

## Day 23 — Electron IPC

**Goal**

Create reliable communication between React, Electron, and Python.

**Tasks**

- Configure Electron IPC.
- Expose safe functionality through the preload script.
- Allow React to request an analysis.
- Pass requests from React to Electron.
- Let Electron start Python.
- Return structured results to React.

**Expected Result**

The complete communication chain works:

```text
React
  ↓
Electron IPC
  ↓
Node.js
  ↓
Python
  ↓
JSON
  ↓
React
```

---

## Day 24 — Automatic Cluster Visualization

**Goal**

Visualize automatically detected populations and noise.

**Tasks**

- Display cluster labels.
- Display different populations separately.
- Display noise separately.
- Connect cluster results to the scatter plot.
- Allow the user to inspect the detected populations.

**Expected Result**

The application can visually distinguish automatically detected populations and noise.

---

## Day 25 — Manual Gating + Automatic Clustering

**Goal**

Combine the two population analysis approaches.

**Tasks**

Support both:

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

Allow their results to be examined within the same application.

Prepare the architecture for comparing manually selected populations with automatically detected populations.

**Expected Result**

The application provides both manual and automatic population detection within one analysis workflow.

---

## Day 26 — Statistics Panel

**Goal**

Create a unified statistics interface.

**Tasks**

Display information such as:

- total number of events;
- selected population size;
- percentage of selected population;
- number of automatically detected clusters;
- number of events in each cluster;
- percentage of each cluster;
- number of noise events;
- percentage of noise;
- Min / Max / Mean / Median for populations.

**Expected Result**

The application provides a complete numerical summary of manual and automatic population analysis.

---

## Day 27 — Export CSV / PNG

**Goal**

Allow the user to save analysis results.

**Tasks**

- Add CSV export.
- Export population statistics.
- Export clustering results.
- Add PNG export for scatter plots.
- Preserve cluster and noise information.

**Expected Result**

The user can save analysis data and visualizations outside the application.

---

## Day 28 — Testing on Multiple FCS Files

**Goal**

Test the complete analysis pipeline on real FCS datasets.

**Tasks**

- Test the application on multiple FCS files.
- Use datasets with different event counts.
- Test different channel combinations.
- Test manual gating.
- Test automatic clustering.
- Test different clustering parameters.
- Record unexpected results.

**Expected Result**

A collection of observations about the behavior of the application across different FCS datasets.

---

## Day 29 — Algorithm Inspection and Documentation

**Goal**

Inspect problematic results and document the final architecture.

**Tasks**

Analyze cases involving:

- excessive noise;
- merged populations;
- split populations;
- insignificant small clusters;
- inappropriate clustering parameters;
- differences between manual gates and automatically detected populations.

Document:

- project architecture;
- FCS processing;
- manual gating;
- preprocessing;
- clustering;
- population analysis;
- statistics;
- React/Electron/Python communication;
- important assumptions and limitations.

**Expected Result**

The project has documented architecture and a clear understanding of the strengths and limitations of its analysis methods.

---

## Day 30 — Final Build and Testing

**Goal**

Prepare the complete MVP for final testing.

**Tasks**

- Build the complete application.
- Verify that the frontend builds successfully.
- Verify that Electron starts correctly.
- Verify that Python can be launched from the application.
- Test FCS loading.
- Test channel selection.
- Test scatter visualization.
- Test manual gating.
- Test selected population analysis.
- Test automatic clustering.
- Test noise detection.
- Test statistics.
- Test export.
- Perform a final end-to-end test.

**Expected Result**

A working desktop MVP capable of:

```text
Load FCS
   ↓
Select channels
   ↓
Visualize data
   ↓
Manually select a population
   ↓
Analyze selected population
   ↓
Preprocess data
   ↓
Automatically detect populations
   ↓
Detect noise
   ↓
Filter insignificant clusters
   ↓
Compare / inspect results
   ↓
Display statistics
   ↓
Export results
```

---

# Development Principles

- The project should remain a realistic MVP rather than attempting to reproduce the full functionality of professional flow cytometry software.
- The application follows a semi-automated analysis approach combining manual gating and automatic population detection.
- Manual gating is used to allow the user to explicitly select and analyze a population.
- Automatic clustering is used to explore dense populations and noise without requiring the user to define every population manually.
- Mathematical clusters should not automatically be treated as biologically correct populations.
- DBSCAN and HDBSCAN are the main density-based approaches for automatic population detection.
- K-Means is used as a baseline for comparison.
- Clustering behavior should be tested experimentally on real FCS data.
- Small-cluster filtering should be treated as a separate analysis step rather than assuming every detected cluster is meaningful.
- The Python analysis component should remain sufficiently independent from the Electron/React interface so that it can be tested separately.
- Communication between the desktop interface and the analysis engine should use structured data, represented as JSON.
- The project should avoid unnecessary complexity such as deep learning, 3D analysis, databases, cloud infrastructure, authentication, Docker, or a separate Python HTTP server.

The target architecture is:

```text
Electron
  ├── React + TypeScript frontend
  │
  └── Node.js main process
          ↓
       Python analyzer
          ↓
     FlowKit / NumPy / Pandas /
     SciPy / scikit-learn / HDBSCAN
          ↓
        JSON
          ↓
     React visualization
```

---

# Future Development

The current roadmap focuses on building and testing the semi-automated MVP.

Potential future development may include:

- more advanced gating tools;
- polygonal gates;
- multiple simultaneous gates;
- hierarchical population analysis;
- additional clustering algorithms;
- more advanced preprocessing;
- improved visualization;
- population comparison;
- more advanced filtering techniques.

These features should only be considered after the core manual-gating and automatic-clustering workflows have been implemented and tested.

---

# Accuracy Notes

The roadmap has been adapted from the original project plan to reflect the actual development progress.

The main change is that manual gating and selected-population analysis were implemented before automatic clustering. These features are now considered an intentional part of the project's semi-automated workflow rather than temporary deviations from the roadmap.

The current implementation includes **Day 27 — Export CSV / PNG**. Automated
checks are recorded as passed; manual Electron GUI and representative FCS
validation remain outstanding, so overall verification is partial.

Day 28 real-file testing has been run; see the verification section below for
observations and remaining checks. Day 29 has not been implemented.

The roadmap preserves the original long-term goal of implementing K-Means, DBSCAN, HDBSCAN, noise detection, small-cluster filtering, statistics, export, and final testing, while reorganizing their position to match the current architecture of the application.

## Day 11 implementation notes

The roadmap is currently maintained in this README; there is no separate Roadmap.md.

`frontend/src/population.ts` defines a selected population as complete event records,
channel names, source file and original event count. Scatter samples are visualization
only. Population statistics and histograms accept this dataset directly and do not
reload the FCS file. The dataset copies the gate response records and channels so later
changes to the response cannot change the population. Clear Gate, axis changes and
opening a file clear the active dataset. Pending gate responses cannot restore a cleared
population. Multiple population management and clustering remain future work.

Run `npm test` and `npm run build` from `frontend`.
Automated coverage includes independent records, all-channel statistics, selected-only
histograms, empty datasets, constant values and 200,000-event populations.
A real FCS regression also verified loading, scatter sampling, full-data gating and an
empty gate (37,395 source events / 10,000 scatter points / 14,274 selected events).
Interactive Electron verification remains pending: open a file, draw/apply a gate,
change the population histogram channel, clear the gate, change X/Y and open another
file. Day 11 is partially completed until this interactive check is performed.


## Day 12 implementation notes

The roadmap remains in this README (Day 12: Population Management and Comparison
Foundation). Existing Day 11 population statistics and histograms are reused.

Use **Save population** after Apply Gate to retain a population in the current
file session. Each snapshot has a UUID, name, complete independent event records,
source file and source event count, X/Y gate channels and numerical boundaries,
percentage and all-channel Min / Max / Mean / Median statistics. The collection
is keyed by population ID and retains source metadata for future comparisons.
Saved populations can be inspected under **Saved populations**. Saving the same
active result twice is disabled; applying another gate permits another save.
Clear Gate and axis changes clear only the active selection. Opening a file
clears the saved collection, including when file selection is cancelled, matching
the existing file-opening reset behavior. Data is held in memory for the current
session; disk persistence, comparison algorithms and clustering are outside Day 12.

Verification: all 6 population tests pass, including independent saved snapshots,
multiple identifiers/gates/statistics, empty populations and invalid gate metadata.
Interactive Electron verification remains pending: open an FCS file, save two
different gates, inspect their statistics, clear the active gate, change axes,
and confirm both snapshots remain; open another file and confirm the collection
clears. Day 12 is partially completed until this interactive workflow is verified.

## Day 13 — Data Preprocessing

Implemented: open an FCS file, choose **Clustering channels** under **Data preprocessing**, optionally disable **Standardize channels**, then click **Prepare dataset**.

Preprocessing uses all raw events, independently of scatter sampling and manual gates. Rows containing NaN or infinity in any chosen channel are removed. The dataset retains the chosen channel order, numerical rows, zero-based original event indices, removed event indices, counts, source file, and scaler mean/scale. StandardScaler is fitted only to retained rows; empty datasets are safe. The UI displays counts and a five-row preview while keeping the complete result in state. Results are cleared when preprocessing settings or the file change. No clustering is performed in Day 13.

Verification: `venv/Scripts/python.exe -m unittest discover -s backend/tests -v`; in `frontend`, run `npm test`, `npm run lint`, and `npm run build`. The Python integration test generates an FCS file and checks preprocessing alongside existing manual gating. Manual Electron GUI verification remains outstanding.

## Day 14 — K-Means Baseline

Implemented: prepare a dataset using Day 13, choose **Number of clusters**, and click **Run K-Means**. K-Means reuses the complete prepared matrix without reloading the FCS file or repeating preprocessing. Results retain labels and original event indices, cluster sizes, centers in preprocessing units, and inertia. Runs use `random_state=42` and `n_init=10` for a reproducible baseline.

The original retained-event scatter and colored cluster scatter use identical events, axis ranges, and original channel units (StandardScaler is inverted for display). Choose either axis from the preprocessing channels. Plots show up to 2,000 evenly sampled retained events; all retained events are clustered. Changing preprocessing settings or preparing a new dataset clears clustering results; changing the cluster count clears the previous result. Manual gating and saved populations remain available.

Empty datasets, invalid cluster counts, non-finite data, and requests for more clusters than distinct rows produce explicit errors. K-Means assigns every retained event and does not detect noise or biologically validate populations. DBSCAN, HDBSCAN, and small-cluster filtering are outside Day 14.

Automated verification passed: 8 Python tests (including known groups, original-event mapping, reproducibility, large JSON via stdin, legacy command compatibility, FCS reading and manual gating), 6 frontend population tests, lint, and frontend/Electron build. Manual Electron GUI verification remains outstanding, so verification of Day 14 is partial.

## Day 15 — DBSCAN

Implemented: after **Prepare dataset**, set **eps** (default 0.5) and **min_samples** (default 5), then click **Run DBSCAN**. scikit-learn DBSCAN uses all prepared rows without reloading FCS or repeating preprocessing. eps uses prepared units (standardized when StandardScaler is enabled). Labels retain original event indices; `-1` denotes noise. A KDTree count-only check selects the execution path: up to 5,000,000 neighbor links use scikit-learn DBSCAN; denser datasets use exact Euclidean DBSCAN expansion with scikit-learn KDTree queries, storing one neighborhood at a time. No events are sampled or discarded. The dense fallback reduces memory use but can still take quadratic time for difficult datasets. Electron reports the exit code if Python terminates without stderr. Results include cluster sizes and noise count/percentage, including the all-noise case.

The existing scatter component is shared with K-Means. Clusters use colors and noise is gray; original and labeled plots use matching events, axes and original channel units. Up to 2,000 retained events are displayed while all retained events are analyzed. Changing parameters or preprocessing clears results. K-Means, manual gating and saved populations remain available. Parameter experiments, HDBSCAN and small-cluster filtering remain outside Day 15. Clusters are mathematical groups, not biologically validated populations.

Verification: 12 Python tests and 6 frontend tests pass; lint and frontend/Electron build pass. Tests cover groups with noise, original-event mapping, all-noise data, duplicate/single events, validation, stdin integration and existing K-Means/FCS/manual gating. Manual Electron GUI verification remains outstanding; Day 15 verification is partial. Manual check: prepare an FCS dataset, run DBSCAN, inspect clusters/noise, change axes and parameters, rerun, and confirm preprocessing changes clear results; also verify K-Means and manual gating.
DBSCAN dense-data regression: 8 clustering tests pass, including forced fallback compared against scikit-learn on random data, duplicate points, separated groups and noise. A synthetic dense dataset of 750,000 events at eps=0.5 completed with one cluster and no noise in about 2.3 seconds (including input construction, excluding Python startup). This replaces the previous memory-budget rejection. The user-reported real FCS dataset remains unverified.

## Day 16: DBSCAN parameter experiments

The existing DBSCAN command, complete prepared dataset, event mapping and scatter plots are reused. No new clustering algorithm or small-cluster filtering was introduced.

## Running experiments

1. Load an FCS file and prepare the desired clustering channels. StandardScaler is enabled by default; eps is measured in prepared data units.
2. In DBSCAN parameter experiments, enter comma-separated min_samples values (default: 5, 10, 20; at most five distinct values).
3. Run parameter experiments. Each minimum is tested with eps 0.1, 0.2, 0.3, 0.5 and 0.7, sequentially on all retained events.
4. Compare cluster counts, noise counts/percentages, smallest cluster, clusters below 1% of retained events, and largest cluster percentage. Percentages use all retained events, including noise.
5. Use View to inspect a run with the existing original-versus-cluster scatter plots. The displayed parameters identify the run independently of the single-run input fields.

Completed results remain available if a subsequent run fails. Preparing another dataset clears the experiment results. Unmounting the analysis stops scheduling further runs after the current Python call finishes.

## Controlled experiment observations

Automated tests use nine one-dimensional events in prepared units: 0, 0.15, 0.3, 0.8, 0.95, 1.1, 3, 3.15, 9.

| eps | min_samples | Cluster sizes | Noise |
| --- | --- | --- | --- |
| 0.1 | 2 | none | 9 |
| 0.2 | 2 | 3, 3, 2 | 1 |
| 0.2 | 3 | 3, 3 | 3 |
| 0.2 | 5 | none | 9 |
| 0.7 | 2 | 6, 2 | 1 |
| 10 | 2 | 9 | 0 |

The test runs all five required eps values with minimums 2, 3 and 5. The additional eps 10 case demonstrates a single cluster on this particular dataset. Increasing eps connects the two triplets; increasing min_samples removes the pair and can turn everything into noise. These are mathematical observations on synthetic data, not biological conclusions or recommended FCS parameters.

## Verification and limits

Backend regression tests cover preprocessing, FCS file loading, manual gating, K-Means, DBSCAN, event mapping and the controlled parameter experiment. Frontend tests cover experiment combinations and sequential execution, input validation, partial failure, summaries and existing population analysis. Frontend production build and lint are checked separately.

Manual Electron GUI verification and experiments on a representative user FCS sample remain outstanding; no such sample is stored in this repository. The existing FCS regression uses a generated FCS fixture. Day 16 is partially complete pending those manual checks. Large datasets can make a series of DBSCAN runs slow. No parameter is automatically declared optimal, and cluster identifiers are local to each run.

## Day 17 - HDBSCAN

Implemented and automatically verified. Overall verification is partial: manual Electron GUI checks and validation on representative user FCS files remain outstanding.

## Existing functionality reused

Preprocessing, complete retained data/original event indices, optional StandardScaler, K-Means, DBSCAN, Day 16 experiments and scatter/noise rendering already existed. `hdbscan==0.8.44` was already pinned and installed; import was verified. No dependency installation or duplicate analysis pipeline was needed.

## Implementation and usage

Load an FCS file, select clustering channels and prepare data. In the new HDBSCAN panel, set `min_cluster_size` (default 5, minimum 2) and `min_samples` (default 5, minimum 1), then click **Run HDBSCAN**. Inspect cluster sizes, percentages, noise counts and the colored scatter; noise is gray. Choose X/Y channels to inspect other projections.

The backend runs `hdbscan.HDBSCAN` with Euclidean distance, EOM extraction and one core-distance worker. The `hdbscan` command uses the existing stdin JSON bridge and returns labels, original event indices, cluster count, cluster sizes and noise count. Label -1 denotes noise. Invalid parameters, empty/nonfinite matrices and invalid event mappings return structured errors; a singleton safely returns noise.

Clustering uses all retained events without reloading FCS. The shared scatter shows up to 2,000 sampled events in original channel units; counts use complete results. Changing parameters clears the displayed result. Preparing new data removes the previous panels/results through the existing workflow.

`min_cluster_size` controls HDBSCAN extraction. No later-stage post-clustering small-cluster filter or Day 18 algorithm comparison was introduced. Detected clusters are mathematical groups without biological validation.

Parameter semantics: [HDBSCAN API](https://hdbscan.readthedocs.io/en/latest/api.html), [parameter selection](https://hdbscan.readthedocs.io/en/latest/parameter_selection.html).

## Verification

- Python regression suite: 18 tests passed, including four new HDBSCAN tests and existing FCS parsing/manual gating checks.
- Additional generated FCS -> preprocessing -> HDBSCAN integration test passed: 19 Python tests in total across these runs.
- Controlled generated data produced two clusters of 30 events and one noise event, preserving original event indices and input data.
- Coverage includes invalid parameters, NaN/infinity, empty data, invalid indices, singleton, duplicates, all-noise output, JSON serialization and stdin success/errors.
- `npm test`: all 9 frontend regression tests passed.
- `npm run build`: Electron TypeScript, frontend TypeScript and Vite passed.
- Sandbox initially blocked Node child processes and Python temporary-file access; affected checks passed outside the sandbox.

Manual Electron checklist remains: load a representative FCS file, prepare channels, run HDBSCAN, inspect cluster colors/gray noise, change axes and parameters, re-prepare data, and check manual gating plus existing clustering panels. Generated FCS fixtures do not verify biological interpretation or performance on large user datasets.


## Day 18 - DBSCAN vs HDBSCAN

Implemented with automated verification. Overall verification remains partial pending
manual Electron checks and representative user FCS validation.

### Reused implementation

Day 15 DBSCAN, Day 16 experiments, Day 17 HDBSCAN, the stdin JSON bridge and
complete Day 13 prepared data already worked. The new comparison calls those same
commands sequentially; it does not reload FCS, repeat preprocessing or cluster a
scatter sample. The existing clustering component also renders comparison results.
Manual gating, saved populations and standalone clustering panels remain available.
No Day 19 small-cluster filtering was introduced.

### Usage

Prepare a dataset, then use **DBSCAN vs HDBSCAN**. Set DBSCAN eps/min_samples and
HDBSCAN min_cluster_size/min_samples independently. Click **Compare DBSCAN and
HDBSCAN**. The table compares cluster counts, noise counts/percentages and every
cluster size/percentage, using all retained events as denominator. Both successful
results must refer to identical original event indices in identical order before
the pair is displayed. A failure is reported without displaying an incomplete pair.

The two scatter plots share X/Y selectors, event samples and axis ranges, using
original channel units. Up to 2,000 events are shown; all retained events are
clustered. Noise is gray. Cluster identifiers/colors are local to each algorithm,
so matching identifiers do not imply matching populations. Parameter changes clear
the comparison. Preparing new data, changing preprocessing settings or opening
another file removes the comparison through the existing dataset lifecycle.
Unmounting stops scheduling the second command; an already running Python command
is allowed to finish and its stale response is ignored.

### Controlled observations and MVP decision

The regression fixture contains two Gaussian groups of 30 events, one invalid row
and one distant event. StandardScaler is applied after removing the invalid row;
both methods receive the same 61 rows and original event indices.

| Method | Parameters | Cluster sizes | Noise |
| --- | --- | --- | --- |
| DBSCAN | eps=0.1, min_samples=5 | 30, 30 | 1 (1.64%) |
| DBSCAN | eps=0.000001, min_samples=5 | none | 61 (100%) |
| DBSCAN | eps=100, min_samples=5 | 61 | 0 (0%) |
| HDBSCAN | min_cluster_size=10, min_samples=5 | 30, 30 | 1 (1.64%) |

On this fixture both methods recover the separated groups at the listed settings;
DBSCAN also demonstrates excessive noise and merging as eps changes. This is a
synthetic observation, not a recommended parameter set or biological validation.
For the MVP retain both: DBSCAN gives explicit radius control and existing parameter
experiments; HDBSCAN provides an alternative to inspect when radius selection is
problematic. Neither fewer noise events nor more clusters alone establishes better
populations. The fixture does not establish superiority on real FCS data, differing
densities or large datasets; that choice requires representative files and manual
inspection. No automatic winner or biological interpretation is assigned.

### Verification

- Existing Python regression suite: 19 tests passed, covering FCS loading, manual
  gating, preprocessing, K-Means, DBSCAN/experiments and HDBSCAN.
- Two additional Day 18 Python tests passed: same-data comparison, parameter effects,
  event mapping, input preservation and all-noise results (21 Python tests in total).
- Frontend: 12 tests passed, including identical complete payloads, independent
  parameters, sequential calls, failures, mismatched mappings, stale requests,
  validation and all-noise results.
- `npm run lint` and `npm run build` passed, including Electron TypeScript.
- Sandbox blocked Node child processes and Python temporary FCS access; affected
  checks passed with permission outside the sandbox.

Manual checklist: load a representative FCS file, prepare channels, run comparison,
inspect table totals and gray noise, change shared axes, change each algorithm's
parameters and rerun. Re-prepare data and open another file to check reset behavior;
verify manual gating, saved populations and standalone clustering still work.
Manual Electron GUI verification and representative FCS experiments remain pending,
so Day 18 verification is partial. Comparison can be slow on large datasets because
both complete analyses run sequentially.

## Day 19 - Small Cluster Filtering

Implemented as reversible postprocessing of complete clustering assignments.
Overall verification remains partial pending manual Electron checks and
representative user FCS validation.

### Reused implementation and behavior

Existing algorithms already return complete event labels, original event indices
and cluster sizes; scatter plots already render label `-1` as gray noise. Day 16
counts clusters below 1% for experiments but does not filter them. Day 19 reuses
these results and plots without rerunning Python, preprocessing or FCS loading.
The pure TypeScript helper is independent of React; backend JSON is unchanged.

Use **Minimum population size (events)** in a clustering panel or the shared
DBSCAN/HDBSCAN comparison. Default `1` preserves the original result. A cluster
with strictly fewer events than the threshold becomes noise; a cluster exactly
at the threshold survives. Counts use every analyzed event, never the scatter
sample. Existing noise remains noise and all event indices remain in order.
Invalid thresholds show an error and temporarily display the unfiltered result.

The filter applies to K-Means, DBSCAN, selected DBSCAN experiment results and
HDBSCAN. Comparison uses one threshold for both methods and updates its table
and both plots. Surviving cluster identifiers and colors stay stable; gaps in
identifiers are intentional. The summary reports before/after counts and added
noise. K-Means inertia continues to describe the original fit. Day 16 experiment
tables retain original algorithm results; the selected scatter and its summary
reflect the filter. Reset to `1` to restore assignments without recomputation.
Preparing another dataset resets the filter through the existing component lifecycle.

This is an optional size rule, separate from HDBSCAN `min_cluster_size`, not a
biological validity test. Small groups can be relevant; no universally appropriate
minimum is prescribed. Manual gating and saved population datasets are unchanged.
No Day 20 pipeline or later roadmap work was introduced.

### Verification

- Frontend: 17 tests passed, including threshold boundaries, complete assignments,
  unchanged inputs and event mapping, all-noise/empty/all-filtered cases, invalid
  thresholds, reversibility and existing regression tests.
- The actual React SVG renderer was checked for gray reassigned events, stable
  survivor colors and identifiers, preserved points and restored output.
- `npm run lint` and `npm run build` passed, including Electron TypeScript.
- Node test/build child processes required execution outside the sandbox.
- All 21 Python regression tests passed, including FCS loading, manual gating,
  preprocessing, existing clustering and comparison. Temporary FCS access required
  execution outside the sandbox.

Manual checklist: load a representative FCS file and prepare data; run each
algorithm and the paired comparison. Choose a threshold above a small cluster's
size, verify gray points, table totals and added noise; check exact-size equality,
all-filtered results and restoration with `1`. Select different experiment runs,
change axes, prepare data again and open another file. Confirm manual gating,
saved populations and standalone analysis still work. These manual Electron and
representative FCS checks remain outstanding, so Day 19 verification is partial.

## Day 20 - Unified Python Analyzer

Implemented in `backend/analyzer.py` as an independent Python API. Existing
preprocessing and all three clustering functions are reused. The frontend and
its reversible Day 19 filtering remain unchanged. No Day 21 CLI or later UI
integration is introduced.

```python
from backend.analyzer import analyze_fcs

result = analyze_fcs(
    "sample.fcs", ["FSC-A", "SSC-A"],
    algorithm="dbscan", parameters={"eps": 0.5, "min_samples": 5},
    standardize=True, minimum_population_size=10,
)
```

Run/import from the repository root. The file is loaded once; all raw events
are passed to existing channel selection, finite-row cleaning and optional
StandardScaler. Clustering uses every retained row, never a scatter sample.
Supported algorithms and defaults: `kmeans` (`n_clusters=2`), `dbscan`
(`eps=0.5`, `min_samples=5`), `hdbscan` (`min_cluster_size=5`, `min_samples=5`).
These are software defaults, not validated biological parameter recommendations.
Unknown algorithms/parameters and invalid settings raise errors. Empty or entirely
invalid selected data raise ValueError through existing clustering validation.
File and library errors propagate to the caller rather than being hidden.

The result contains:

- `preprocessing`: complete prepared matrix, channels, scaler, counts and retained/
  removed original indices;
- `original_clustering`: unchanged algorithm result, including fit metadata;
- `clustering`: filtered labels, original indices, cluster sizes and noise count;
- `filtering`: threshold, removed cluster identifiers and reassigned count;
- `statistics`: each surviving cluster and noise, with label, count, percentage
  and Min/Max/Mean/Median for selected channels in original units.

Filtering follows Day 19: sizes strictly below the threshold become `-1`; exact
equality survives, existing noise remains noise and survivor identifiers are
preserved. `statistics.clusters` explicitly associates identifiers with counts
(identifiers may have gaps). Percentages use all retained events as denominator.
Invalid rows are removed data, not noise. Empty noise has count/percentage zero
and null channel statistics. Original labels and the complete prepared data remain
available for further analysis. Results support strict JSON serialization;
non-finite statistics raise an error. Detected clusters are mathematical groups,
not biologically validated populations.

Verification: all 26 Python tests (21 existing plus 5 analyzer tests) and all 17
frontend regression tests passed; lint and frontend build passed. Tests include
generated FCS loading, one-load behavior, standalone algorithm equivalence,
cleaning/mapping, original-unit statistics, filtering boundaries, original result
preservation, empty/all-noise/all-filtered cases and invalid inputs. Sandbox blocked
temporary FCS access and Node child processes; affected checks passed outside it.
Manual Electron GUI checks and representative user FCS validation remain pending,
so overall Day 20 verification is partial. The new API is not yet exposed in UI.

## Day 21 - Python CLI

`backend/cli.py` provides a thin terminal interface to the existing Day 20
`analyze_fcs` API. It reuses loading, preprocessing, clustering, filtering and
statistics without duplicating them. Existing Electron commands are preserved.
Run from the repository root with the project's Python environment:

```powershell
.\venv\Scripts\python.exe -m backend.cli "C:\data\sample.fcs" --channels FSC-A SSC-A --algorithm dbscan --eps 0.5 --min-samples 5
.\venv\Scripts\python.exe -m backend.cli "C:\data\sample.fcs" --channels FSC-A SSC-A --algorithm kmeans --n-clusters 2 --no-standardize
.\venv\Scripts\python.exe -m backend.cli "C:\data\sample.fcs" --channels FSC-A SSC-A --algorithm hdbscan --min-cluster-size 5 --min-samples 5 --minimum-population-size 10
.\venv\Scripts\python.exe -m backend.cli --help
```

The file argument and `--channels` are required. Quote file paths and channel
names containing spaces. Channel order is preserved. Defaults are identical to
the Python API: DBSCAN, standardization enabled, minimum population size 1 and
the selected algorithm's existing parameter defaults. `--standardize` and
`--no-standardize` explicitly enable/disable scaling. Parameters belonging to a
different algorithm are rejected. These defaults are not biological guidance.

Process contract for a future Node.js caller:

- Exit `0`: stdout contains exactly one strict JSON result followed by a newline,
  with the unchanged Day 20 result structure (complete data and event mapping).
- Exit `1`: analysis/import/serialization failure; stdout is empty and stderr
  contains a JSON error with `success: false` and `message`. Library diagnostics
  may also appear on stderr; consume results only on exit `0`.
- Exit `2`: invalid command-line syntax or incompatible algorithm flags;
  argparse writes usage and an error to stderr, leaving stdout empty.
- `--help` writes human-readable help to stdout and exits `0`.

Dependency diagnostics are redirected to stderr. JSON is serialized completely
with `allow_nan=False` before stdout is written, preventing partial success
output on serialization failure. Capture stdout/stderr separately and pass
arguments as an array when adding the Node.js caller in Day 22. The CLI returns
the complete analysis and can produce large output; no export or sampling stage
is added here. Node.js/Electron integration is outside Day 21.

Verification: all 30 Python tests passed, including 4 CLI tests covering argument
validation, option forwarding, isolated stdout, strict serialization failure,
missing files, invalid analysis settings and real subprocess analysis of generated
FCS data with all three algorithms, compared with direct API results. All 17
frontend regression tests, lint and frontend build passed. Sandbox restrictions
on temporary FCS access and Node child processes required rerunning checks outside
the sandbox. Representative user FCS validation and manual Electron GUI checks
remain outstanding, so overall verification is partial.

## Day 22 - Node.js Launches Python

`frontend/electron/analyzer.ts` exports `runAnalysis` for Node.js/Electron main
process callers. It launches the existing Day 21 CLI using `child_process.spawn`
and returns a Promise containing its unchanged complete JSON result. Existing
`run-python` commands remain available. No new IPC/preload or React flow is added;
that integration belongs to Day 23.

After `npm run build` in `frontend`, a Node.js caller can use:

```javascript
import { runAnalysis } from './frontend/dist-electron/electron/analyzer.js'

const result = await runAnalysis({
  filePath: 'C:/data/sample.fcs',
  channels: ['FSC-A', 'SSC-A'],
  algorithm: 'dbscan',
  parameters: { eps: 0.5, min_samples: 5 },
  standardize: true,
  minimumPopulationSize: 1,
})
```

The request also supports K-Means `n_clusters` and HDBSCAN `min_cluster_size` /
`min_samples`. Algorithm parameter defaults and validation remain owned by Python.
The module resolves the repository and virtual-environment interpreter relative
to its source/compiled location, sets the Python working directory explicitly,
and accepts optional `{ pythonPath, projectRoot }` as its second argument.
Relative FCS paths resolve from the calling Node process's working directory.
Paths and channel names are separate arguments, with no shell interpolation.
UTF-8 stdout/stderr are collected separately and parsed only after process close.

Successful stderr diagnostics do not corrupt JSON. Spawn failures, nonzero exits
and malformed/non-object JSON reject with `PythonAnalysisError`, including
`exitCode`, `signal` and `stderr`. The result is typed `unknown` at this transport
boundary; a future UI consumer must narrow it against the analyzer schema.
Complete output is buffered in memory; large files may require substantial memory.
No timeout or cancellation is introduced in this step.

Automated verification covers actual Node -> Python CLI -> generated FCS analysis
for all three algorithms, equality with direct CLI output, channel order, event
mapping, scaling/filter options, paths with spaces and Unicode, exit codes 1/2,
missing interpreter, chunked JSON, stderr diagnostics and invalid JSON.
Manual Electron GUI checks and representative user FCS validation remain pending;
overall verification is partial.

Verification results: all 30 Python regression tests and all 19 Node/frontend
tests passed; lint and frontend/Electron production build passed. A compiled
module smoke check also reached the real Python CLI and received the expected
missing-file analysis error. Sandbox initially blocked process spawning and
temporary FCS access; affected checks passed outside the sandbox.

## Day 23 - Electron IPC

The React `Unified file analysis` panel sends the loaded FCS path, selected
channels, algorithm and standardization setting through
`window.electronAPI.analyzeFcs(request)`. It shows a busy state, errors and the
complete JSON result. Algorithm parameters use Python defaults in this panel;
the typed bridge also accepts the existing algorithm parameters and minimum
population size. Automatic cluster visualization belongs to Day 24.

The fixed `analyze-fcs` IPC handler validates the untrusted payload (including
allowed keys and algorithm-specific parameter names) before reusing Day 22
`runAnalysis`. Python retains numerical/domain validation. No Python launcher,
preprocessing or clustering implementation is duplicated. The existing
`run-python`, file selection, manual gating and clustering tools remain available.
The preload exposes the dedicated method without exposing raw IPC, interpreter
selection or process options; context isolation remains enabled.

The shared `AnalysisRequest` / `AnalysisResponse` contract uses a cloneable envelope:
`{ success: true, result }` or `{ success: false, error: { message, exitCode,
signal, stderr } }`. Complete analyzer JSON is unchanged inside `result`, typed
`unknown` at this transport boundary. React only renders JSON here; later
visualization consumers must validate/narrow its schema. The error envelope
preserves diagnostics that Electron would discard from custom Error objects.
Output remains buffered in memory; timeout and cancellation are not added.

Run `npm run build`, then `npm test` and `npm run lint` inside `frontend`.
The new IPC tests use compiled Electron modules and therefore require the build.
Tests cover the compiled preload with an Electron mock, existing bridge methods,
rejected payloads, cloneable diagnostics and real generated-FCS analysis through
the IPC handler for all three algorithms. They do not launch an Electron window.
For manual verification, start `npm run dev` and `npm run electron` in separate
frontend terminals, load an FCS file, select channels in `Unified file analysis`,
and run each algorithm; check JSON, loading/error behavior and existing manual gates.

Day 23 verification: all 30 Python tests, all 23 Node/frontend tests, lint and
frontend/Electron production build passed. Sandbox initially blocked process
spawning and temporary FCS access; affected checks passed outside it. Manual
Electron GUI and representative user FCS validation remain outstanding, so
overall verification is partial.


## Day 24 - Automatic Cluster Visualization

The existing `Unified file analysis` result now feeds an automatic population
viewer. No additional FCS load, preprocessing or clustering is performed.
Existing standalone clustering, manual gating and saved populations are preserved;
Day 25 integration is described below.

The viewer validates the consumed JSON fields, finite matrix/scaler dimensions,
cluster labels and exact original-event mapping before plotting. It uses the
analyzer's filtered assignments and restores original channel units from the
returned scaler. Invalid data produce a visible error; complete JSON remains
available in a collapsed details panel.

A table identifies clusters by their original zero-based labels, including gaps,
and noise by label -1, with complete event counts and percentages of retained
events. Colors reuse the existing clustering color function; noise is gray.
Use View cluster, View noise or View all events to inspect populations separately.
X/Y selectors use analyzed channels (a single channel can serve both axes).
Point tooltips show original event indices, labels and original-unit coordinates.
Detected clusters are mathematical groups requiring biological validation.

Each view samples at most 2000 matching events deterministically; selecting a
small population samples within that population so it remains inspectable.
Counts always use all assignments. Axis ranges and cluster colors stay fixed
when changing the inspected population. Removed invalid rows are excluded and
are not reported as noise. The complete analysis remains in memory and JSON;
large inputs still carry the existing IPC/memory cost.

Verification: 30 Python tests, 26 Node/React tests, lint and the frontend/Electron
production build passed. Tests cover actual React SVG output, original-unit
coordinates, stable colors/ranges, noise and separate cluster views, complete
counts versus sampling, empty/all-noise/single-channel/constant data and rejected
malformed mappings. Generated FCS results for all three algorithms pass through
the real Python/IPC path and the visualization adapter. Sandbox process and
temporary-file restrictions required affected checks outside the sandbox.

Manual checklist: start Electron, load a representative user FCS, select channels
in Unified file analysis and run each algorithm. Inspect cluster/noise counts,
point tooltips, separate views and X/Y changes. Rerun with other channels, open
another file and check reset/error/loading behavior. Confirm manual gates, saved
populations and older clustering panels still work. Manual Electron GUI and
representative user FCS validation remain outstanding, so overall Day 24
verification is partial.

## Day 25 - Manual Gating + Automatic Clustering

Automated verification: all 30 Python tests, all 27 Node/React tests, lint without
warnings and frontend/Electron production build passed. Sandbox restrictions
required running process/temp-file-dependent checks outside the sandbox.

Both existing detection paths now feed a shared population workflow inside
Unified file analysis. Apply a manual gate, optionally save it, and run automatic
analysis for the same open file. Expand current/saved manual populations,
detected clusters and noise to inspect their channel statistics in original units.
Existing manual plots, histograms, saved collections and automatic scatter views
are reused and remain available. This adds no FCS loads or clustering calls.

The shared `WorkflowPopulation` adapter records method, source file, channels,
membership and percentage denominator. Manual percentages refer to file events;
automatic percentages refer to retained events. It rejects cross-file results.
Clearing a gate removes only the current manual selection; saved populations and
the automatic result remain. Opening a file resets the session; changing automatic
settings clears that automatic result without clearing manual selections.

For future comparisons, manual descriptors preserve gate boundaries and automatic
descriptors preserve original event indices, including noise. Manual event records
currently lack original indices, explicitly represented as null. No event overlap
metric or biological equivalence is inferred from record positions or coordinates.
Statistics use complete populations, independently of scatter sampling. Automatic
statistics reuse the existing statistics helper on reconstructed original-unit data;
the original analyzer result and complete manual event records remain untouched.

Manual verification remains outstanding: in Electron, open a representative FCS,
apply and save a gate, run each automatic algorithm, and inspect both result types.
Clear/reapply the gate, change manual axes and automatic settings, then open another
file. Confirm saved populations and automatic results remain independent and reset
with the file session. Overall verification is partial until these checks pass.

## Day 26 — Statistics Panel

**Implementation (Day 26)**

The Statistics panel inside Unified file analysis extends the Day 25 population
workflow. It uses the loaded file event count and existing complete population
descriptors, without additional FCS reads, Python calls or statistics algorithms.
The summary table shows current/saved manual populations, every detected cluster
and noise with counts, percentages and explicit denominators. Automatic cluster
count, retained events and events removed during preprocessing are shown separately.
Manual percentages use all file events; automatic percentages use retained events.
Overlapping manual populations must not be summed.

Expand a population to inspect existing Min/Max/Mean/Median in original channel
units. Empty populations have zero counts/percentages and unavailable statistics;
missing analysis is distinguished from a computed zero-cluster or zero-noise result.
Existing gates, saved datasets, automatic scatter views and reset behavior remain.
No Day 27 export functionality is included.

Verification: all 30 Python tests, all 28 Node/React tests, lint without warnings
and frontend/Electron production build passed. Regression coverage includes
shared original-unit statistics and independent memberships; panel rendering
checks totals, percentage denominators, gapped cluster identifiers, zero noise,
all-noise results, empty selection, absent analysis and cross-file errors.
Sandbox process/temp-file restrictions required affected checks outside it.

Manual verification remains outstanding: start Electron, load a representative
FCS, apply/save/clear gates and run each algorithm. Check panel counts against
existing views, expand channel statistics, change settings and open another file
to verify resets. Overall Day 26 verification is partial until these checks pass.


## Day 27 — Export CSV / PNG

Implemented using existing complete workflow populations and validated analyzer
assignments, with no additional FCS loading or clustering.

Use **Export statistics CSV** in the Statistics panel for current/saved manual
populations, detected clusters and noise. Per-channel rows include population
identity, source, method, count, unrounded percentage, explicit denominator,
Min/Max/Mean/Median in original units and manual gate boundaries. Missing
statistics are blank. **Export clustering CSV** saves every retained event's
original zero-based index, filtered cluster label, noise designation, algorithm
and analyzed channel values in original units. Noise retains label -1 and cluster
identifiers are preserved. Invalid preprocessing rows have no assignment and are
excluded. Manual events lack original indices and are exported as statistics.

Use **Export scatter PNG** beside manual, standalone clustering/comparison and
unified automatic scatter plots. PNG saves the displayed axes, gate, points and
colors at double resolution on white, retaining gray noise. It contains the
displayed sample; CSV contains complete data. Select View all events in the
unified viewer to export a combined plot. Downloads use the existing Electron
browser mechanism with names statistics.csv, clustering.csv and scatter.png.
CSV uses UTF-8 BOM, CRLF, quoted fields and spreadsheet formula neutralization
for text. Exports do not mutate datasets and are buffered in memory.

Verification: all 30 Python tests, production build, all 32 Node/React tests and lint without warnings
passed. Tests cover CSV escaping, complete event mappings beyond plot sampling,
noise, original units, missing statistics and PNG canvas/resource handling using
browser API mocks. Existing Python regression checks passed. Sandbox
restrictions required process/temp-file checks outside the sandbox.

Manual Electron downloads, actual PNG rasterization and representative user FCS
validation remain outstanding; overall Day 27 verification is partial. Check
CSV rows/counts/indices and noise externally; inspect PNGs for manual gates,
each algorithm, combined/separate noise views and comparison plots. Change axes,
clear results and reopen a file to check resets and disabled export controls.

## Day 28 verification (2026-12-01)

Status: **partially completed**. Existing analysis functions were reused, with
a targeted manual channel-selection correction; no UI, analysis algorithms or
future roadmap features were added. The existing suites
already cover generated FCS, CLI/Node/IPC, population rendering and exports.
Day 28 adds real instrument-file coverage and records failures rather than
claiming a fully working application.

Run the reproducible inspection from the repository root:

```powershell
.\venv\Scripts\python.exe -m backend.validate_multiple_fcs
# Or specify your own files (paths may contain spaces):
.\venv\Scripts\python.exe -m backend.validate_multiple_fcs "C:\data\sample.fcs"
```

The default fixtures come from the installed fcsparser 0.2.8 test data, under
`venv/Lib/site-packages/fcsparser/tests/data/FlowCytometers`. No FCS files are
copied into this repository. A different installation may omit these fixtures;
provide explicit paths in that case. These are instrument fixtures, not a
representative user cohort or biologically validated reference populations.
The command emits JSON observations to stdout, progress/diagnostics to stderr,
and exits 1 if any file/check fails. Do not use Python's `-O` option: checks use
assertions. [day28-observations.json](day28-observations.json) contains the actual
observations before the correction, parameter values, channel names, input
SHA-256 hashes and timings. The table below describes that initial run.

| Fixture | Events | Channel pairs | Outcome |
| --- | ---: | --- | --- |
| cyflow_cube_8 | 725 | FSC/SSC; TIME/DOUBLET | All 12 automatic checks passed; both manual gates failed |
| FACSCaliburHTS Sample_Well_A02 | 37,395 | FSC-H/SSC-H; FL2-W/Time | All 12 automatic checks passed; first gate passed (14,274 events), second failed |
| FACS_Diva | 83,411 | Time/FSC-A; Alexa700-A/APC-Cy7-A | All 12 automatic checks passed; first gate passed (20,907 events), second failed |
| Guava Muse | Not loaded | Not available | Loader rejected multiple data sets |

Each pair uses K-Means k=2/3, DBSCAN eps=0.05/0.15 with min_samples=10/20,
and HDBSCAN min_cluster_size=20/50 with min_samples=5/10. Standardization is
enabled and minimum population size is 1. Complete assignments are checked
against finite raw-event indices; cluster/noise counts and original-unit
Min/Max/Mean/Median are independently checked against raw event membership.
All 36 automatic runs passed these checks and strict JSON serialization.
Successful manual gates use inclusive per-axis quartile bounds; complete
selected records/counts/percentages are checked against raw data. Successful
scatter checks returned 10,000 points for each large file. Scatter verification
is skipped within a pair if the preceding gate fails.

Unexpected results from the initial run (manual gating issues are corrected
as described below):

- Manual gating fails with `Cannot index with multidimensional key` for both
  cyflow pairs and Calibur FL2-W/Time. Existing pandas MultiIndex channel
  selection can return DataFrames instead of one-dimensional Series.
- Diva Alexa700-A/APC-Cy7-A gating attempted an 83,411 by 83,411 allocation
  (51.8 GiB), raising MemoryError. This failure motivated the channel-selection
  correction and regression coverage described below.
- Guava Muse is rejected with `MultipleDataSetsError`; the current loader does
  not select among multiple FCS data sets.
- Clustering is highly parameter/channel sensitive: Calibur FSC-H/SSC-H DBSCAN
  changed from 33 clusters/2,364 noise events to 2/832. Diva Time/FSC-A HDBSCAN
  changed from 980 clusters/37,445 noise events to 3/673. Technical time/doublet
  channels also form mathematical groups; these are not biological conclusions.
- The slowest recorded complete analysis/check took 77.319 seconds (Diva
  fluorescence DBSCAN). Timings include validation and concurrent checks;
  they are observations, not controlled performance benchmarks.

Environment: Python 3.12; FlowKit 1.3.2, FlowIO 1.4.0, fcsparser 0.2.8,
pandas 2.3.3, NumPy 2.5.3, scikit-learn 1.9.0, hdbscan 0.8.44.
Regression verification: all 30 Python tests and all 32 Node/React tests passed;
lint and frontend/Electron production build passed. Sandbox blocked temporary
FCS access and Vite process spawning; affected checks passed outside it.
The real-file inspection intentionally exits 1 for the recorded failures.

Remaining verification: in Electron, load multiple representative user files,
apply/save/clear gates, change axes and automatic settings, inspect every
algorithm and Statistics, verify session reset after reopening a file, and
check CSV downloads and actual PNG rendering. No interactive Electron window
was tested in this run. AGENTS.md's last verified Current State is therefore
retained until the remaining validation is performed.

### Day 28 continuation: manual channel selection

`read_scatter_data` and `apply_rectangular_gate` now resolve each PnN channel
through FlowKit's `get_channel_events(source="raw")`. Both axes are one-dimensional
NumPy arrays with one value per event, independent of optional PnS marker names.
The inclusive rectangular mask is applied by row position to the complete
event table; returned all-channel records, percentages and JSON fields remain
unchanged. Scatter continues to use FlowKit's existing 10,000-event subsample.

`backend/tests/test_manual_channels.py` covers absent, mixed and repeated PnS
labels, reversed axes, inclusive boundaries, an empty gate, identical axes,
unknown channels and 12,001 complete events beyond the scatter sample. It checks
the actual sampled coordinates against FlowKit and the complete selected records.
No additional FCS load or clustering step was added to existing workflows.

Reverification results are preserved separately in
[day28-observations-after-fix.json](day28-observations-after-fix.json); the initial
report is retained as evidence of the original failures. All six manual
gate/scatter checks and all 36 automatic analysis checks passed on the three
supported fixtures:

| Fixture | First pair gate count | Second pair gate count | Scatter per pair |
| --- | ---: | ---: | ---: |
| cyflow_cube_8 | 288 | 385 | 725 |
| FACSCaliburHTS | 14,274 | 18,107 | 10,000 |
| FACS_Diva | 20,907 | 31,708 | 10,000 |

The previously failing Diva fluorescence gate now returns all 31,708 matching
records without a quadratic mask allocation. The actual legacy
`backend/main.py apply_gate --stdin` command also passed a Cyflow membership
check (288 of 725 events), confirming JSON transport through the Python entry
point used by manual gating. Full verification passed: 32 Python tests,
32 Node/React tests, lint and frontend/Electron production build. The final
regression-test variant was also rerun separately (2 tests passed).

The default inspection still exits 1 solely because Guava Muse contains
multiple data sets, an unsupported input shape explicitly recorded in the
report. This is separate from the passing regression suites. Selecting a data
set within such files is outside this correction. Day 28 remains partially
verified until interactive Electron and representative user-file checks above
are performed; no GUI/download/PNG verification is claimed by these tests.

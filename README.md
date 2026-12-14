# Embedded ADC System — JackMarinoSim

Jack Marino's SPE 800 architecture manual and hardware-free simulator.

## Assignment 4: Hardware Power Budgets

Current work is on `week4-hardware-power-budgets`, based on Assignment 3 commit
`d1765dd43e93`. The new [Hardware Power Budgets chapter](dsnHardwarePowerBudgets.tex)
addresses Exercise 8.3 (manual v1.52): separate pin/load configurations,
datasheet limits and test conditions, fan-out/noise margins, GPIO/rail LEDs,
USB power states, whole-board current, voltage drop and review recommendations.

The worked estimate is **71.683 mA plus an unknown module-current increment**.
It conditionally fits a confirmed 100 mA total allocation; it is not a guaranteed
hardware pass. Actual module/host configuration, LED identity, supply path and
measurements remain TBD. The always-powered load fails the cited suspend limits.
Jack Marino completed the plain-English walkthrough review on December 13,
2026. The [owner review record](dsnHardwarePowerBudgets.tex) covers understanding
of the analysis, assumptions and limits. Hardware validation, independent hand
recalculation and teammate review remain Pending; OMS remains Proposed.

Reproduce the numbers with `python dsnPowerBudget.py --check`. This checks
arithmetic and generated chapter values, not hardware. The complete-manual build
retains the PDF and source inventory in the branch's `dsnArchitecture` artifact.
Assignment 3's owner approval and Pending teammate review are preserved below.

The Assignment 3 work is on `week3-uml-architecture`, based on the preserved
`week2` requirements baseline. It proposes a host application that acquires
through an FTDI SDK, records data while acquisition continues, reports status,
and handles stop and SDK read errors. The Arduino breadboard experiment does
not replace the FTDI assignment boundary.

## Read the architecture

The editable source of truth is [dsnManual.tex](dsnManual.tex). Assignment 3
content is included in the corresponding chapters:

| Content | Source |
| --- | --- |
| Alternatives and owner-approved Design B (ARC-005) | [Architecture overview](dsnAssignmentThreeOverview.tex) |
| Use-case diagram and UC-07 table | [Use cases](dsnAssignmentThreeUseCases.tex) |
| Class diagram, ten responsibility entries and contracts | [Logical view](dsnAssignmentThreeLogical.tex) |
| Normal, shutdown and SDK-error sequences; state machine | [Process view](dsnAssignmentThreeProcess.tex) |
| Representative links to existing requirements and evidence plans | [Traceability](dsnAssignmentThreeTrace.tex) |
| Open decisions, team review and submission inventory | [Review package](dsnAssignmentThreeReview.tex) |

For the **current compiled PDF and exact-source ZIP**, open the latest successful
[Architecture document workflow](https://github.com/JackMarino0982/JackMarinoSim/actions/workflows/dsnDocumentBuild.yml)
for the required branch/commit and download its `dsnArchitecture` artifact.
`dsnBuildRevision.txt` identifies the compiled source commit. The root
`dsnManual.pdf` is the original uploaded template PDF, not the current build.

The workflow builds the complete manual, bibliography, glossary and index,
checks references, and retains logs, source inventory/hashes and architecture
checks. On a configured TeX environment, use `make -f makefileMacLinux pdf`;
document navigation checks use `python dsnCheckArchitecture.py`.

## Status

Jack Marino approved **Design B and the reviewed conceptual behavior on December 7, 2026**,
including concurrent reading/recording, status, queue overflow, errors and orderly
shutdown. The [approval record](dsnAssignmentThreeOverview.tex) defines the scope.
Teammate design review, engineering verification/validation and final package
acceptance remain **Pending**; the new worker design is not implemented.
`TBD_Partner2` is an unassigned placeholder. Hardware/SDK decisions, numeric
limits and decision dates remain TBD, owned by Jack Marino. OMS remains Proposed.
No later reference-architecture chapters were consulted for this initial design.

The separate simulator's existing software evidence is described in
[dsnSimulatorGuide.txt](dsnSimulatorGuide.txt) and
[dsnSimulatorTestResults.txt](dsnSimulatorTestResults.txt). It does not implement
or verify the new FTDI worker architecture and has no working Live Hardware path.

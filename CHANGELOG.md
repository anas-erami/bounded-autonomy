# Changelog

All notable repository changes are recorded here.

## [1.0.0] - 2026-12-17

### Added

- Added the self-contained paper HTML, authoritative 11-page PDF, and three generated figure assets.
- Added code to reproduce the paper figures and the Section 6 toy simulation.
- Added a dry-run-first Appendix B mock-protocol runner with an explicit opt-in for local model inference.
- Added citation metadata, license files, contribution guidance, security contact, and a GitHub Actions reproduction workflow.

### Fixed

- Made the simulation use independent random streams derived from the root seed and condition index.
- Kept the output labels and monitor logic aligned with Table 3: W blocks each publish attempt, and T counts attempted-publish episodes whose sampled duration exceeds four hours.
- Ensured the figure scripts write the requested PNG files at 300 dpi using the specified grayscale-safe palette.

### Notes

- The paper is a preprint and has not been peer-reviewed.
- The Section 6 simulation is a toy harness demonstration, not an LLM benchmark.
- Appendix B is a proposed protocol and has not been run.
- The DOI and repository URL in the citation metadata must be replaced when they are assigned.

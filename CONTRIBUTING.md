# Contributing

Thank you for helping improve the paper or its reproducibility materials.
The paper is a preprint, and corrections are welcome through issues and pull requests.

## Open an issue

Use an issue for a factual correction, citation problem, reproducibility failure,
accessibility improvement, or focused suggestion.
Before opening one, check for an existing issue on the same point.

A useful issue includes:

- A short, specific title.
- The file, section, figure, or command involved.
- Reproduction steps, including the operating system and Python version when relevant.
- The expected result and the actual result.
- A log excerpt or small example that isolates the problem.
- A source or citation for proposed factual changes.

Do not include credentials, personal data, or private incident information.
Use the private reporting route in `SECURITY.md` for a code vulnerability.

## Submit a pull request

1. Fork the repository and create a focused branch.
2. Keep the change small enough to review and explain its motivation.
3. Preserve the paper's qualified claims and stated limitations.
4. Do not describe the Appendix B proposal as a completed study.
5. Add or update tests and documentation when behavior changes.
6. Run the relevant reproduction commands from the repository root.
7. Check that generated figures use the specified palette and 300-dpi output.
8. Confirm that the simulation output and JSON export are reproducible.
9. Open a pull request with a concise summary and test results.
10. Link the related issue when there is one.

## Code and review style

Use natural names such as `n_episodes`, `attempt_prob`, `ttl_hours`, and `rng`.
Keep functions direct and readable; avoid abstraction that hides a simple simulation.
Do not add inline comments to Python files.
Use a one-line lowercase module docstring and add function docstrings only when useful.
Use f-strings for formatted output and group imports by standard library and dependencies.

Reviewers should be able to reproduce the reported behavior from the submitted files.
A passing toy simulation is not evidence of model safety or deployment performance.
Issues and pull requests may receive requests for clarification or revision.

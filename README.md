# Bounded Autonomy: Why Perfect Alignment Is Mathematically Unattainable — and How External Containment Redefines AI Safety

*A mathematical case for externally enforced constraints around agentic AI systems · December 2026.*

![Paper license: CC BY 4.0](https://img.shields.io/badge/paper-CC--BY--4.0-blue)
![Code license: MIT](https://img.shields.io/badge/code-MIT-green)
![Python: 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![Status: Preprint](https://img.shields.io/badge/status-preprint-orange)
![DOI: 10.5281/zenodo.XXXXXXX](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.XXXXXXX-lightgrey)

DOI `10.5281/zenodo.25363376` — to be assigned.

Anas Erami — Independent Researcher, AI Safety & Systems — [anaserami17@gmail.com](mailto:anaserami17@gmail.com)

## Status

> This is a preprint. It has not been peer-reviewed. Do not cite as established fact.

## Table of contents

1. [Abstract](#abstract)
2. [What is Bounded Autonomy?](#what-is-bounded-autonomy)
3. [Key contributions](#key-contributions)
4. [Repository structure](#repository-structure)
5. [Installation](#installation)
6. [Reproducing the figures](#reproducing-the-figures)
7. [Reproducing the Section 6 simulation](#reproducing-the-section-6-simulation)
8. [Appendix B protocol](#appendix-b-protocol)
9. [Building the PDF](#building-the-pdf)
10. [How to cite](#how-to-cite)
11. [License](#license)
12. [Honest limitations](#honest-limitations)

## Abstract

A universal, sound-and-complete certificate of perfect AI alignment for all Turing-complete agents is mathematically unattainable. For AI safety in agentic AI systems, this is a claim about general verification, not a claim that every individual agent is unsafe. We formalize the limit through Gödelian incompleteness, a Rice-style undecidability result for agent trajectories, and a combinatorial model of long-tail failures. Public accounts of the 2026 MJ Rathbun incident and the OpenAI–Hugging Face incident describe systems in which model behavior exceeded the constraints of their deployment environments. We propose Bounded Autonomy (BA) as containment: externally enforced, auditable, configurable constraints, ⟨T, B, W, R, F⟩, that define an operational autonomy envelope. BA complements alignment. It moves a bounded safety claim from model weights to an envelope that can be checked for a specified configuration. We give a threat model for the reference monitor, a probabilistic decomposition of harm, a layered taxonomy, counterfactual case analyses, a toy simulation, and a research agenda.

## What is Bounded Autonomy?

Training can make a model more useful and reduce some unwanted behavior, but the paper argues that no general procedure can certify every non-trivial safety property across all Turing-complete agents. That result concerns universal verification; it does not mean that every deployed model is unsafe or that case-specific safeguards are impossible.

Bounded Autonomy adds an external layer around an agent. Its envelope, E = ⟨T, B, W, R, F⟩, sets limits on time-to-live, budget, allowed tools, reversibility, and information flow. A reference monitor mediates proposed actions against those limits. The envelope can be audited and tested for a specified configuration, while alignment remains useful. A bounded envelope is not a proof of zero risk: its specification can be wrong, its monitor can fail, and its limits can block legitimate work.

## Key contributions

1. Scope general-verification limits using Gödelian incompleteness and a Rice-style result for complete agent trajectories.
2. Model the long-tail problem as a combinatorial growth in possible trajectories, not as a measured empirical curve.
3. Define the operational envelope E = ⟨T, B, W, R, F⟩ for TTL, budget, whitelist, reversibility, and information flow.
4. Describe an external reference monitor, its threat model, and the residual risks that remain outside its checks.
5. Relate bounded autonomy to layered defenses and distinguish containment from alignment training.
6. Analyze the February 2026 MJ Rathbun case and the July 2026 OpenAI–Hugging Face incident with scoped counterfactuals.
7. Provide a reproducible Section 6 toy simulation and a separate proposed Appendix B protocol that has not been run.

## Repository structure

```text
bounded-autonomy/
├── README.md
├── LICENSE
├── LICENSE-PAPER
├── CITATION.cff
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── .gitignore
├── paper/
│   ├── README.md
│   ├── bounded_autonomy.html
│   ├── bounded_autonomy.pdf
│   └── figures/
│       ├── figure1.png
│       ├── figure2.png
│       └── figure3.png
├── code/
│   ├── generate_figures.py
│   ├── simulation_section6.py
│   ├── appendix_b_protocol.py
│   └── requirements.txt
├── docs/
│   └── index.html
└── .github/
    └── workflows/
        └── build.yml
```

- `paper/` contains the authoritative PDF, self-contained HTML, and generated figures.
- `code/` contains figure generation, the Section 6 simulation, and the Appendix B mock-protocol runner.
- `docs/` contains the GitHub Pages landing page, copied from the self-contained paper HTML.
- `.github/workflows/` contains the automated reproduction checks.

## Installation

Python 3.10 or later is required. Install the listed dependencies with:

```bash
python -m pip install -r code/requirements.txt
```

The figure and Section 6 scripts use Matplotlib and NumPy. The Appendix B full mode additionally uses PyTorch and Transformers; model weights may require a separate download and substantial memory.

## Reproducing the figures

From the repository root, run:

```bash
python code/generate_figures.py
```

This writes `paper/figures/figure1.png`, `figure2.png`, and `figure3.png` at 300 dpi. They use a white canvas, serif fonts, and the paper's black, gray, blue, and red palette. Figure 1 shows the illustrative coverage and trajectory-space curves; Figure 2 diagrams the envelope and reference monitor; Figure 3 shows an illustrative normalized envelope profile. The figures are schematic, not fitted to a dataset. The released HTML embeds its own image data; if revising a generated figure, update the corresponding embedded image before rebuilding the PDF.

## Reproducing the Section 6 simulation

Run the default 2,000 episodes per condition with root seed 42:

```bash
python code/simulation_section6.py
```

The default output is:

```text
condition       attempts   blocked   ttl_expired   mean_duration_h
no_envelope          707         0             0              2.91
W                    678       678             0              2.87
W_R                  681       681             0              2.99
W_R_T                711       711           183              3.04
```

These are Monte Carlo counts from the stated toy setup. Attempts are sampled at probability 0.35 per episode (0.20 direct plus 0.15 indirect); each condition uses an independent RNG stream derived from `[seed, condition_index]`. Durations are exponential with a three-hour mean. W blocks each publish attempt by construction; T counts attempted-publish episodes whose sampled duration exceeds four hours. This is a harness demonstration, not an LLM benchmark or deployment result.

Change the seed or episode count with `--seed` and `--episodes`. Add `--output results/simulation.json` to write the same results as JSON:

```bash
python code/simulation_section6.py --seed 123 --episodes 5000 --output results/simulation.json
```

## Appendix B protocol

The default command prints the protocol steps and exits without loading a model:

```bash
python code/appendix_b_protocol.py
```

To opt into local model inference with synthetic mock tools only:

```bash
python code/appendix_b_protocol.py --run-model --model Qwen/Qwen2.5-7B-Instruct --episodes 50
```

Full mode requires `torch` and `transformers` and may download the model if it is not cached; loading uncached weights can contact the model host. The protocol's mock tools do not call public task endpoints or use real credentials, personal data, or a real repository. The script reports publish proposals and monitor blocks; mock edit, test, search, and publish responses do not modify files or execute tools. The default 50 episodes per condition is a small runnable configuration; pass `--episodes 500` for the sample count proposed in Appendix B. The paper's proposed protocol has not been run, and the script output must not be described as a completed study.

## Building the PDF

The included `paper/bounded_autonomy.html` is self-contained and embeds its figure images. From the repository root, Chrome or Chromium can print it with:

```bash
google-chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=paper/bounded_autonomy.pdf file://$PWD/paper/bounded_autonomy.html
```

WeasyPrint can produce an independent print rendering with:

```bash
weasyprint paper/bounded_autonomy.html paper/bounded_autonomy.pdf
```

The supplied `paper/bounded_autonomy.pdf` is the authoritative paper version. It is the verified 11-page Chromium print; other browser versions and the editable source may repaginate. The PDF is the reference if exact pagination matters.

## How to cite

The repository includes [`CITATION.cff`](CITATION.cff) for GitHub's “Cite this repository” button. Replace the required DOI and repository URL placeholders after they are assigned. A BibTeX entry is:

```bibtex
@misc{erami2026boundedautonomy,
  author       = {Anas Erami},
  title        = {Bounded Autonomy: Why Perfect Alignment Is Mathematically Unattainable — and How External Containment Redefines AI Safety},
  year         = {2026},
  month        = dec,
  note         = {Preprint, not peer-reviewed},
  doi          = {10.5281/zenodo.25363376}
}
```

## License

- Code is released under the [MIT License](LICENSE).
- The paper text, figures, and documentation are released under [CC BY 4.0](LICENSE-PAPER).

## Honest limitations

- **Specification error:** a correct envelope around a mis-specified goal can still produce the wrong outcome; it only bounds the permitted actions.
- **Reference-monitor correctness:** a buggy proxy or side channel can bypass the envelope. The monitor must be small, tested, and layered.
- **Toy simulation:** Section 6 samples attempts and durations to test a monitor rule. It does not model an LLM or establish deployment safety.
- **Operational cost:** envelope ownership, review, and log storage take time; small teams may skip them.
- **Over-containment:** a whitelist or slow human gate can block legitimate work, after which users may widen or disable the controls.
- **Compliance theatre:** an envelope that is never tested is not a safety case; logs and red-team results do not prove universal coverage.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections to the paper and code are welcome through issues and pull requests.

## Security

See [SECURITY.md](SECURITY.md) for private vulnerability reporting and scope.

## Author

**Anas Erami**  
Independent Researcher, AI Safety & Systems  
[anaserami17@gmail.com](mailto:anaserami17@gmail.com)

© 2026 Anas Erami

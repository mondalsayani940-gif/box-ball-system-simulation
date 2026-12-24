# Takahashi–Satsuma Box–Ball System: Simulation and Soliton Statistics

A reproducible Python project implementing the capacity-one Takahashi–Satsuma box–ball system (BBS), testing conservation laws, and studying soliton statistics under Bernoulli random initial conditions.

## Research questions

1. Does one BBS time step conserve the total number of balls?
2. Is the soliton spectrum preserved by the dynamics?
3. How do the mean number of solitons and the longest soliton vary with initial ball density?
4. Do simulations show different longest-soliton scaling below, at, and above density 1/2?

## Mathematical model

A configuration is a finite binary sequence `eta = (eta_1, ..., eta_n)`, where `1` denotes a ball and `0` an empty box. It is embedded in an infinite line of empty boxes.

One time step is a left-to-right carrier sweep:

- Start with an empty carrier.
- At an occupied box, pick up its ball.
- At an empty box, deposit one ball if the carrier is nonempty.
- Continue through enough empty boxes for the carrier to become empty.

An isolated block of `s` consecutive balls followed by at least `s` empty boxes translates `s` sites to the right in one time step. Such a travelling wave is an `s`-soliton.

### Soliton decomposition by 10-elimination

For a finite binary word, repeatedly remove all non-overlapping adjacent `10` pairs. Let `rho_k` be the number of pairs removed in round `k` (rounds are numbered from 1). Then:

- `rho_k` is the number of solitons of size at least `k`;
- the number of solitons of size exactly `k` is `rho_k - rho_(k+1)`;
- the longest soliton size is the number of nonempty elimination rounds.

This gives a convenient algorithmic soliton spectrum. The project tests that this spectrum is invariant under BBS time evolution.

## Repository structure

```text
box-ball-system-simulation/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── bbs.py
│   ├── solitons.py
│   └── experiments.py
├── scripts/
│   ├── run_conservation_tests.py
│   ├── run_density_experiment.py
│   └── plot_trajectory.py
├── tests/
│   └── test_bbs.py
├── results/
│   ├── figures/
│   └── tables/
└── notebooks/
    └── 01_box_ball_system_exploration.ipynb
```

## Setup

Python 3.10 or later is recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the project

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

Run explicit conservation checks:

```bash
python scripts/run_conservation_tests.py
```

Run Monte Carlo experiments:

```bash
python scripts/run_density_experiment.py
```

Optional: save a space-time diagram for a sample configuration:

```bash
python scripts/plot_trajectory.py
```

Generated CSV files are saved in `results/tables/`; plots are saved in `results/figures/`.

## Monte Carlo design

For each density `p`, the initial state consists of `N` independent Bernoulli(p) sites. Each replicate is an independent configuration. The experiment records:

- total number of balls;
- total number of solitons;
- longest soliton size;
- counts of solitons of each size.

The default density grid includes values below, at, and above `p = 0.5`. The random seed is fixed for reproducibility.

**Important interpretation:** the simulations are finite-size numerical experiments, not proofs of asymptotic theorems. In particular, results near and above `p = 0.5` can be sensitive to system size. The project should report sample means, standard deviations, and uncertainty intervals rather than making claims from one run.

## Validation strategy

The code checks:

1. **Mass conservation:** the number of balls is unchanged after every update.
2. **Carrier empty at sweep completion:** the carrier has deposited all balls into the padded empty tail.
3. **Soliton-spectrum conservation:** the multiset of soliton sizes is unchanged by a BBS update.
4. **Isolated soliton motion:** a block of `s` balls followed by `s` empty boxes shifts right by `s` sites.

The finite simulation uses a sufficiently long empty tail to represent the infinite empty lattice for each update.

## References

- D. Takahashi and J. Matsukidaira, “Box and ball system with a carrier and ultradiscrete modified KdV equation,” *Journal of Physics A: Mathematical and General*, 30 (1997), L733–L739. [DOI](https://doi.org/10.1088/0305-4470/30/21/005).
- L. Levine, H. Lyu and J. Pike, “Double jump phase transition in a soliton cellular automaton.” [Preprint](https://lionellevine.github.io/box-ball.pdf). This work studies random initial configurations and the longest-soliton regimes around density 1/2.

## Scope and limitations

This repository implements the standard capacity-one, binary BBS on a finite initial word embedded in an otherwise empty infinite lattice. It does not implement periodic boundary conditions, box capacity greater than one, or a finite-capacity carrier.

# Takahashi–Satsuma Box–Ball System: Simulation and Soliton Statistics

A reproducible computational study of the **Takahashi–Satsuma Box–Ball System (BBS)**, a one-dimensional integrable cellular automaton. This project implements carrier-based dynamics, investigates soliton decomposition, verifies conservation laws, and explores statistical behaviour under Bernoulli random initial configurations using Python.

## Research Objectives

This project investigates four questions:

1. Does BBS time evolution preserve the total number of balls?
2. Is the soliton spectrum invariant under the dynamics?
3. How do the mean number of solitons and the longest soliton depend on initial ball density?
4. How does the distribution of the longest soliton change across different initial ball densities?

## Mathematical Background

A BBS configuration is represented by a finite binary sequence

$\eta = (\eta_1, \eta_2, \ldots, \eta_n)$

where 1 represents a ball and 0 represents an empty box.

The system evolves through a carrier-based update:

- The carrier picks up a ball whenever it encounters an occupied box.
- It deposits a ball at an empty box whenever it carries at least one ball.
- The process continues until the carrier becomes empty.

An isolated block of \(s\) consecutive balls followed by at least \(s\) empty boxes moves \(s\) sites to the right in one time step. This travelling structure is called an **\(s\)-soliton**.

### Soliton Decomposition: 10-Elimination

The soliton structure is extracted by repeatedly removing all non-overlapping adjacent `10` pairs.

Let \(\rho_k\) denote the number of pairs removed in elimination round \(k\). Then:

- \(\rho_k\) counts solitons of size at least \(k\).
- The number of solitons of size exactly \(k\) is \(\rho_k-\rho_{k+1}\).
- The number of nonempty elimination rounds gives the longest soliton size.

This procedure provides an algorithmic representation of the soliton spectrum.

## Computational Methodology

### 1. BBS Simulation

Implemented a carrier-based update algorithm in Python to evolve binary configurations and investigate soliton propagation.

### 2. Conservation-Law Verification

Developed automated tests to examine:

- Conservation of total ball number.
- Conservation of the soliton spectrum.
- Completion of the carrier sweep.
- Translation of isolated solitons.

### 3. Monte Carlo Experiments

Generated independent Bernoulli random initial configurations across nine densities:

\[
p\in\{0.1,0.2,\ldots,0.9\}.
\]

For each density, the experiment records:

- Total number of balls.
- Number of solitons.
- Longest soliton size.
- Soliton-size distribution.

Statistical summaries include sample means and standard deviations.

## Experimental Results

The numerical experiments investigate how soliton statistics change as the initial density varies.

Two primary quantities are analysed:

1. Mean number of solitons versus initial density.
2. Mean longest-soliton size versus initial density.


The following visualisations illustrate the system dynamics and density-dependent soliton statistics.

### 1. Box–Ball System Space-Time Evolution

![BBS Space-Time Diagram](results/figures/bbs_space_time_diagram.png)

### 2. Mean Soliton Count vs Initial Density

![Soliton Count vs Density](results/figures/soliton_count_vs_density.png)

### 3. Mean Longest Soliton Size vs Initial Density

![Longest Soliton vs Density](results/figures/longest_soliton_vs_density.png)

The figures are generated using the simulation scripts and are available in the `results/figures/` directory. Corresponding numerical data are stored in `results/tables/`.


**Interpretation:** These experiments provide finite-size numerical observations. They should not be interpreted as proofs of asymptotic scaling laws or phase-transition behaviour.

### Numerical Data and Statistical Summary

The simulation generates two datasets:

| File | Description |
|---|---|
| [density_summary.csv](results/tables/density_summary.csv) | Aggregated statistics for each initial density, including mean and standard deviation of soliton counts and longest-soliton sizes. |
| [density_replicates.csv](results/tables/density_replicates.csv) | Individual Monte Carlo observations, including ball counts, soliton counts and longest-soliton sizes. |

The datasets enable further statistical analysis, comparison across initial densities, and reproducibility of the computational experiments.

### Numerical Results
## Numerical Results

Monte Carlo experiments were conducted using Bernoulli initial configurations with:

- **System size:** 300 boxes
- **Density values:** 0.1 to 0.9, in increments of 0.1
- **Repetitions:** 100 per density
- **Total configurations:** 900
- **Random seed:** 2027

### Key observations

- The mean number of solitons increased from **26.45** at density 0.1 to a maximum observed value of **74.87** at density 0.5, before decreasing to **28.08** at density 0.9.
- The mean longest-soliton size increased from **2.21** at density 0.1 to **240.03** at density 0.9.
- The simulations show a clear dependence of soliton statistics on the initial ball density.

These are finite-size numerical observations for a system of 300 boxes and 100 repetitions per density. They should not be interpreted as proof of a phase transition or an asymptotic scaling law.

Monte Carlo simulations were conducted using 300 boxes and 100 independent repetitions for each initial density.

| Density (p) | Mean soliton count | SD | Mean longest soliton | SD |
|:---:|---:|---:|---:|---:|
| 0.1 | 26.45 | 4.33 | 2.21 | 0.66 |
| 0.2 | 47.87 | 5.42 | 3.51 | 0.95 |
| 0.3 | 62.58 | 4.48 | 5.20 | 1.50 |
| 0.4 | 71.73 | 4.42 | 8.74 | 3.10 |
| 0.5 | 74.87 | 4.78 | 21.18 | 8.46 |
| 0.6 | 72.65 | 5.04 | 67.25 | 16.10 |
| 0.7 | 63.14 | 4.99 | 122.55 | 16.08 |
| 0.8 | 48.06 | 5.06 | 180.72 | 13.51 |
| 0.9 | 28.08 | 4.52 | 240.03 | 9.77 |

*SD denotes sample standard deviation across the 100 independent repetitions.*

### Statistical Observations

1. **Soliton count:** The mean number of solitons increases from density 0.1, reaches a maximum of 74.87 at density 0.5, and subsequently decreases.

2. **Longest soliton:** The mean longest-soliton size increases substantially with density, from 2.21 at density 0.1 to 240.03 at density 0.9.

3. **Different statistical behaviours:** The number of solitons and the longest-soliton size exhibit distinct density-dependent trends.

4. **Finite-size effects:** These observations are based on configurations of length 300 and should not be interpreted as proof of asymptotic scaling or a phase transition.




## Repository Structure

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
├── notebooks/
│   └── 01_box_ball_system_exploration.ipynb
└── results/
    ├── figures/
    └── tables/
```

## Installation

Python 3.10 or later is recommended.

Clone the repository:

```bash
git clone https://github.com/mondalsayani940-gif/box-ball-system-simulation.git
cd box-ball-system-simulation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

Run conservation checks:

```bash
python scripts/run_conservation_tests.py
```

Run Monte Carlo experiments:

```bash
python scripts/run_density_experiment.py
```

Generate a space-time trajectory plot:

```bash
python scripts/plot_trajectory.py
```

For interactive exploration, open:

```text
notebooks/01_box_ball_system_exploration.ipynb
```

Generated CSV files are stored in `results/tables/`, while plots are stored in `results/figures/`.


## Validation and Testing

The implementation is validated through automated unit tests and deterministic numerical checks.

### 1. Unit Testing

The project includes 17 automated tests covering:

- Empty and invalid configurations.
- Box–Ball System evolution.
- Conservation of total ball count.
- Conservation of the soliton spectrum.
- Soliton decomposition using repeated adjacent-10 elimination.
- Soliton-size statistics and longest-soliton extraction.
- Reproducibility of Monte Carlo experiments.

Run the complete test suite using:

```bash
python -m unittest discover -s tests -v
```

### 2. Deterministic Conservation Checks

The conservation test script checks whether:

- The total number of balls remains unchanged.
- The soliton-size spectrum is preserved under time evolution.

Run:

```bash
python scripts/run_conservation_tests.py
```

### 3. Monte Carlo Reproducibility

The density experiments use NumPy's random number generator with a fixed default seed of `2027`.

This ensures that identical experiment parameters and software environments produce reproducible results.

The default experiment uses:

- 9 Bernoulli initial-state densities.
- 300 boxes per configuration.
- 100 independent repetitions per density.
- 900 total Monte Carlo simulations.

Summary statistics and replicate-level results are saved as CSV files.

## References

1. D. Takahashi and J. Matsukidaira, “Box and ball system with a carrier and ultradiscrete modified KdV equation,” *Journal of Physics A: Mathematical and General*, 30 (1997), L733–L739. [DOI](https://doi.org/10.1088/0305-4470/30/21/005).

2. L. Levine, H. Lyu and J. Pike, “Double jump phase transition in a soliton cellular automaton.” [Preprint](https://lionellevine.github.io/box-ball.pdf).

## Scope and Limitations

This project implements the standard capacity-one binary BBS on a finite initial configuration embedded in an otherwise empty infinite lattice.

It does not currently implement periodic boundary conditions, box capacity greater than one, or a finite-capacity carrier.

The numerical experiments are finite-size simulations and are intended to support computational investigation of soliton statistics rather than establish general mathematical theorems.

---

**Author:** Sayani Mondal  
**Project:** Computational Mathematics, Cellular Automata and Statistical Simulation  
**Language:** Python  

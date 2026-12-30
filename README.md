# Quantitative Market Risk Modeling and VaR/CVaR Backtesting

## Overview

This project focuses on quantitative market risk analysis, financial return modeling, volatility estimation, Value at Risk (VaR), Conditional Value at Risk (CVaR), and backtesting methodologies.

It is designed to explore historical financial market data and provide a framework for analyzing asset returns, measuring potential financial losses, and evaluating risk estimation methodologies.

The project combines statistical analysis, quantitative finance techniques, financial data preprocessing, and risk model validation concepts.

## Objectives

- Analyze historical equity market data.
- Clean and preprocess financial datasets.
- Calculate and study financial returns.
- Examine return distributions and statistical properties.
- Estimate asset volatility.
- Study Value at Risk (VaR).
- Study Conditional Value at Risk (CVaR).
- Explore historical risk model backtesting.
- Develop advanced quantitative risk validation methodologies.

## Project Structure

```text
quantitative-market-risk-var-cvar/
│
├── notebook/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_returns_analysis.ipynb
│   ├── 03_var_cvar.ipynb
│   ├── 04_backtesting.ipynb
│   └── 05_advanced_backtesting.ipynb
│
├── src/
│   ├── backtesting.py
│   ├── preprocessing.py
│   ├── risk_metrics.py
│   └── utils.py
│
├── figures/
├── rapport/
├── README.md
└── .gitignore
```

## Quantitative Methodology

### 1. Financial Data Cleaning

Preparation of historical market datasets.

The preprocessing module includes:

- Asset filtering.
- Company identification.
- Data selection.
- Initial financial data preparation.

### 2. Financial Returns Analysis

Study of asset return behavior.

The analytical framework includes:

- Historical returns.
- Descriptive statistics.
- Mean returns.
- Standard deviation.
- Skewness.
- Kurtosis.
- Return distribution visualization.
- Normality testing using the Shapiro-Wilk test.

### 3. Volatility Estimation

The project includes historical volatility calculations.

Annualized volatility is calculated using:

σ annual = σ daily × √252

This convention assumes approximately 252 trading days per year.

### 4. Value at Risk (VaR)

Value at Risk is a statistical measure used to estimate a loss threshold over a specified time horizon and confidence level.

The project includes a dedicated VaR/CVaR analysis notebook.

### 5. Conditional Value at Risk (CVaR)

Conditional Value at Risk, also known as Expected Shortfall, focuses on the expected loss beyond the VaR threshold under a specified convention.

It provides additional information about the severity of losses in the tail of a return or loss distribution.

### 6. Risk Model Backtesting

The project includes dedicated notebooks for:

- Backtesting.
- Advanced backtesting.

These components are intended to study the validity and performance of quantitative risk estimates.

The actual implemented tests and their statistical assumptions should be documented alongside their results.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/quantitative-market-risk-var-cvar.git

cd quantitative-market-risk-var-cvar

python -m venv .venv
```

Activate the environment:

```bash
# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Jupyter:

```bash
jupyter notebook
```

## Execution Workflow

Execute the notebooks sequentially:

1. Data Cleaning.
2. Returns Analysis.
3. VaR and CVaR Estimation.
4. Backtesting.
5. Advanced Backtesting.

## Quantitative Risk Considerations

Risk estimates depend on several assumptions:

- Historical observation window.
- Confidence level.
- Holding period.
- Return distribution assumptions.
- Market regime.
- Portfolio composition.
- Model specification.

A valid risk model requires appropriate statistical validation and out-of-sample testing.

## Future Improvements

- Implement Historical Simulation VaR.
- Implement Parametric VaR.
- Implement Monte Carlo VaR.
- Develop Expected Shortfall estimation.
- Implement Kupiec unconditional coverage testing.
- Implement Christoffersen conditional coverage testing.
- Add volatility models such as GARCH.
- Introduce filtered historical simulation.
- Add portfolio-level risk aggregation.
- Develop stress testing and scenario analysis.
- Introduce model validation reports.

## Author

**Abdoul-Latif Coulibaly**

Areas of interest:

- Quantitative Finance
- Market Risk Modeling
- Financial Econometrics
- Statistical Risk Modeling
- Quantitative Research

## License

Specify the appropriate license before public distribution.
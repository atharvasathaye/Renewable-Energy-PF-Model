# Renewable Energy Project Finance Model

> [!NOTE]
> 🚧 This project is under active development. Core features (Excel model, Monte Carlo simulation) are not yet implemented.

A financial model for utility-scale renewable energy assets (100MW Solar), combining Excel cash flow modeling with a Python data ingestion and stochastic analysis layer.

## Overview

This project simulates project finance transactions for renewable energy assets:

1. **Cash Flow Modeling**: Revenue construction, operating expenditure, and cash flow waterfall.
2. **Structuring**: Debt sizing constrained by Target DSCR and a Partnership Flip tax equity structure modeling the ITC and MACRS depreciation under the Inflation Reduction Act.
3. **Return Analysis**: Levered and unlevered IRR, NPV, and payback periods.
4. **Data Ingestion**: Python data layer fetching capital costs from NREL ATB, historical pricing from the EIA API, and PPA comps from Berkeley Lab reports.

## Architecture

- **Excel Model (`model/`)**: Core financial engine executing cash flow waterfall calculations, DSCR-based debt sizing, and tax equity partnership flip modeling.
- **Python Data Layer (`src/`)**: 
  - **Data Ingestion**: Scripts to pull NREL, EIA, and Berkeley Lab data to populate assumptions.
  - **Scenario & Sensitivity**: Monte Carlo simulations running scenario analysis on capacity factors and PPA prices to model IRR distributions.

## Getting Started

### Prerequisites

- Python 3.10+
- Microsoft Excel

### Installation

```bash
git clone https://github.com/atharvasathaye/Renewable-Energy-PF-Model.git
cd Renewable-Energy-PF-Model
pip install -r requirements.txt
```

### Usage

1. Run data ingestion to fetch market data and generate the assumptions CSV:
```bash
python src/ingest_data.py
```
2. Open the Excel model in the `model/` directory and refresh data connections.
3. Run Monte Carlo sensitivity analysis:
```bash
python src/run_monte_carlo.py
```

## Features

- **Tax Equity Modeling**: Partnership flip structures for renewable energy investments.
- **Automated Market Data**: API integrations and scripts for comparable transaction analysis.
- **Dynamic Debt Sizing**: Debt capacity resolution based on lender DSCR covenants.

## Author

Atharva Sathaye


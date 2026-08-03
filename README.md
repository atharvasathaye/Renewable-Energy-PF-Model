# Renewable Energy Project Finance Model

An institutional-grade Project Finance model for a utility-scale renewable energy asset (100MW Solar), combining the industry-standard Excel cash flow modeling with a modern Python data ingestion and stochastic analysis layer.

## Overview

This project simulates the origination, structuring, and execution of a renewable energy project finance transaction. It is designed to match the exact requirements of a Project Finance Analyst, covering:

1. **Pricing Runs & Modeling**: Complete revenue build, opex, and cash flow waterfall.
2. **Structuring**: Debt sizing constrained by Target DSCR and a Partnership Flip tax equity structure modeling the ITC and MACRS depreciation under the Inflation Reduction Act.
3. **Return Analysis**: Levered and unlevered IRR, NPV, and payback periods.
4. **Data & Comps**: A Python data layer fetching real-time capital costs from NREL ATB, historical pricing from the EIA API, and PPA comps from Berkeley Lab reports.

## Architecture

*   **Excel Model (`model/`)**: The core financial engine. Project Finance runs on Excel. It handles the cash flow waterfall, DSCR-based debt sizing, and the tax equity partnership flip.
*   **Python Data Layer (`src/`)**: 
    *   **Data Ingestion**: Scripts to pull NREL, EIA, and Berkeley Lab data to feed the Excel assumptions.
    *   **Scenario & Sensitivity**: Monte Carlo simulations running thousands of scenarios on capacity factors and PPA prices to stress-test the IRR and generate institutional-grade risk profiles.

## Getting Started

### Prerequisites

*   Python 3.10+
*   Microsoft Excel

### Installation

```bash
git clone https://github.com/atharvasathaye/Renewable-Energy-PF-Model.git
cd Renewable-Energy-PF-Model
pip install -r requirements.txt
```

### Usage

1. Run the data ingestion script to fetch the latest market data and generate the assumptions CSV for the Excel model.
```bash
python src/ingest_data.py
```
2. Open the Excel model in the `model/` directory and refresh the data connections.
3. To run advanced stochastic sensitivity analysis on the output, run:
```bash
python src/run_monte_carlo.py
```

## Features for Project Finance Origination

*   **Tax Equity Modeling**: Accurate reflection of partnership flip structures common in renewable energy.
*   **Automated Comps**: Python scraping and API integration to keep comparable transaction analysis up to date.
*   **Dynamic Debt Sizing**: Solves for max debt capacity based on lender DSCR covenants.

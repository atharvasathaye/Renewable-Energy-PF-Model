import pandas as pd
import numpy as np
import requests
import json
import os

class PFDataIngestor:
    def __init__(self):
        self.eia_api_key = os.getenv("EIA_API_KEY", "DEMO_KEY")
        
    def fetch_nrel_atb_capex(self, technology="Utility PV", year=2024):
        """
        Mock function to represent fetching NREL ATB data for Capital Expenditures.
        In production, this would query the NREL API or download the parquet files.
        """
        print(f"Fetching NREL ATB Capex for {technology} in {year}...")
        # Simulated data based on 2023/2024 ATB Moderate scenario
        return {
            "technology": technology,
            "capex_per_kw": 1150.00,
            "opex_fixed_per_kw_yr": 16.50
        }

    def fetch_eia_power_prices(self, region="TEXAS"):
        """
        Mock function to fetch historical wholesale power prices from EIA.
        """
        print(f"Fetching EIA wholesale power prices for region {region}...")
        # Simulated average price
        return {
            "region": region,
            "avg_price_mwh": 32.50
        }

    def generate_excel_inputs(self):
        """
        Aggregates data and formats it into a CSV/JSON for the Excel model to consume.
        """
        nrel_data = self.fetch_nrel_atb_capex()
        eia_data = self.fetch_eia_power_prices()
        
        inputs = {
            "Capacity_MW": 100,
            "Capex_USD": nrel_data["capex_per_kw"] * 1000 * 100,
            "Opex_Fixed_USD": nrel_data["opex_fixed_per_kw_yr"] * 1000 * 100,
            "PPA_Price_Estimate": eia_data["avg_price_mwh"],
            "Target_DSCR": 1.35,
            "Tax_Rate": 0.21
        }
        
        df = pd.DataFrame([inputs])
        output_path = "model_inputs.csv"
        df.to_csv(output_path, index=False)
        print(f"Model inputs saved to {output_path}")

if __name__ == "__main__":
    print("Starting Project Finance Data Ingestion Layer...")
    ingestor = PFDataIngestor()
    ingestor.generate_excel_inputs()
    print("Complete.")

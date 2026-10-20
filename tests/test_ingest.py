import os
import pytest
from src.ingest_data import PFDataIngestor

def test_fetch_nrel_atb_capex():
    ingestor = PFDataIngestor()
    data = ingestor.fetch_nrel_atb_capex("Utility PV", 2024)
    assert data["technology"] == "Utility PV"
    assert data["capex_per_kw"] > 0
    assert data["opex_fixed_per_kw_yr"] > 0

def test_fetch_eia_power_prices():
    ingestor = PFDataIngestor()
    data = ingestor.fetch_eia_power_prices("TEXAS")
    assert data["region"] == "TEXAS"
    assert data["avg_price_mwh"] > 0

def test_generate_excel_inputs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    ingestor = PFDataIngestor()
    ingestor.generate_excel_inputs()
    output_file = tmp_path / "model_inputs.csv"
    assert output_file.exists()
    content = output_file.read_text()
    assert "Capacity_MW" in content
    assert "Capex_USD" in content

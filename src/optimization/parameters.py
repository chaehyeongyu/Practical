from typing import Dict, List
import pandas as pd

def build_index_sets(uptime_df: pd.DataFrame, sku_df: pd.DataFrame, orders_df: pd.DataFrame):
    orders_df = orders_df.copy()
    orders_df["Period"] = orders_df["Year"].astype(str) + "-" + orders_df["Month"].astype(str)
    TIME = orders_df["Period"].unique()
    ASSET = set(uptime_df['asset_id'])
    PROD = set(sku_df['SKU'])
    return TIME, ASSET, PROD, TIME

def build_dicts(rates_df: pd.DataFrame, orders_df: pd.DataFrame):
    RunHours = {}
    BatchSize = {}
    Demand = {}

    for _, row in rates_df.iterrows():
        asset = row["asset_id"]
        product = row["Product"]
        bs = row["Lot Size"]
        brh = row ["batch_run_hours"]
        BatchSize[product] = bs
        RunHours[(product, asset)] = brh

    for _, row in orders_df.iterrows():
        period = row["Period"]
        product = row["Product"]
        d = row["Demand"]
        Demand[(product, period)] = d



import numpy as np
import pandas as pd

# Functions must be applied to raw data dataframes in order

def format_uptime(uptime_df: pd.DataFrame) -> pd.DataFrame:
    uptime_df = uptime_df.copy()
    uptime_df["annual_hours"] = (
        uptime_df["days_per_week"]
        * uptime_df["weeks_per_year"]
        * uptime_df["hours_per_shift"]
        * uptime_df["shifts_per_day"]
    )

    return uptime_df

def format_orders(orders_df: pd.DataFrame, sku_df: pd.DataFrame) -> pd.DataFrame:
    orders_df = orders_df.copy()
    sku_df = sku_df.copy()
    # Match column names
    orders_df.rename(columns={'SKU': 'Product'})

    # Rename sku_df column to match orders_df
    orders_df = orders_df.rename(columns={'SKU': 'Product'})
    # Merge lot size into orders dataframe
    orders_df = orders_df.merge(sku_df[['Product', 'Lot Size']], on='Product', how='left')
    # Compute batches and round up
    orders_df['Batches'] = np.ceil(orders_df['Demand'] / orders_df['Lot Size']).astype(int)
    # Compute portion of allocated batches used to serve actual demand
    orders_df['Batch Service Rate'] = orders_df['Demand'] / (orders_df['Batches'] * orders_df['Lot Size'])
    # Sort by Year and Month
    orders_df = orders_df.sort_values(['Year', 'Month']).reset_index(drop=True)
    orders_df["Period"] = orders_df["Year"].astype(str) + "-" + orders_df["Month"].astype(str)

    return orders_df

def format_rates(rates_df: pd.DataFrame, sku_df: pd.DataFrame) -> pd.DataFrame:
    rates_df = rates_df.copy()
    sku_df = sku_df.copy()

    # Merge Lot Size into rates_df
    rates_df = rates_df.merge(sku_df[['Product', 'Lot Size']], on='Product', how='left')
    # Compute batch_run_hours
    rates_df['batch_run_hours'] = rates_df['Lot Size'] / rates_df['run_rate'] + rates_df['cleanup_time']
    return rates_df

def format_plan(plan_df:pd.DataFrame, orders_df: pd.DataFrame, rates_df: pd.DataFrame) -> pd.DataFrame:
    plan_df = plan_df.copy()
    orders_df = orders_df.copy()
    rates_df = rates_df.copy()

    # Merge plan_df with orders_df to get 'Product' and 'Batches' by proj_id
    plan_with_batches = plan_df.merge(
        orders_df[['proj_id', 'Year', 'Product','Batches']],
        left_on='proj_id',
        right_on='proj_id',
        how='left'
    )
    # Merge with rates_df to get 'batch_run_hours' by (Asset, Product) pair
    plan_with_rates = plan_with_batches.merge(
        rates_df[['asset_id', 'Product', 'batch_run_hours']],
        left_on=['Asset', 'Product'],
        right_on=['asset_id', 'Product'],
        how='left'
    )
    # Compute run_hours
    plan_with_rates['run_hours'] = plan_with_rates['Batches'] * plan_with_rates['batch_run_hours']
    # Drop columns
    plan_with_rates = plan_with_rates.drop(columns=['asset_id'])
    plan_with_rates = plan_with_rates.drop(columns=['batch_run_hours'])
    return plan_with_rates

def planned_capacity_analysis(final_plan_df:pd.DataFrame, uptime_df:pd.DataFrame) -> pd.DataFrame:
    uptime_df = uptime_df.copy()

    annual_asset_workloads = final_plan_df.groupby(['Asset', 'Year'])['run_hours'].sum().reset_index()
    final_df = annual_asset_workloads.merge(
                uptime_df[['asset_id', 'annual_hours']],
                left_on='Asset',
                right_on='asset_id',
                how='left'
            )
    final_df = final_df.drop(columns=['asset_id'])
    return final_df
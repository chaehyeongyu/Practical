from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def plot_batch_sizes(orders_df):
    save_dir = Path("output")
    save_dir.mkdir(exist_ok=True)

    plt.figure(figsize=(10, 6))
    bins = range(1, orders_df['Batches'].max() + 2)
    plt.hist(orders_df['Batches'], bins=bins, edgecolor='black', align='left')
    plt.title('Distribution of Batch Sizes in Order Allocations')
    plt.xlabel('Batch Size')
    plt.ylabel('Frequency')

    # Set x-ticks to integers
    plt.xticks(range(1, orders_df['Batches'].max() + 1))
    plt.grid(axis='y', alpha=0.75)

    plt.savefig(save_dir / f"Batch_Sizes.png")
    plt.close()

def plot_batch_service_rate(orders_df):
    save_dir = Path("output")
    save_dir.mkdir(exist_ok=True)

    plt.figure(figsize=(10, 6))
    plt.hist(orders_df['Batch Service Rate'], bins=30, edgecolor='black', alpha=0.7)
    plt.title('Distribution of Batch Service Rate in Orders')
    plt.xlabel('Batch Service Rate (Portion of batch used to fulfill demand)')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.savefig(save_dir / f"Batch_service_rates.png")
    plt.close()

def plot_run_hours_vs_capacity(df, asset_col='Asset', year_col='Year',
                               run_hours_col='run_hours', capacity_col='annual_hours'):
    """
    Plots run hours vs annual capacity for each asset.
    """
    unique_assets = df[asset_col].unique()
    cmap = cm.get_cmap('viridis', len(unique_assets))

    save_dir = Path("output")
    save_dir.mkdir(exist_ok=True)

    for i, asset in enumerate(unique_assets):
        asset_df = df[df[asset_col] == asset]

        plt.figure(figsize=(10, 6))
        color = cmap(i)

        plt.bar(asset_df[year_col], asset_df[run_hours_col], color=color)
        annual_hours_value = asset_df[capacity_col].iloc[0]
        plt.axhline(y=annual_hours_value, color='r', linestyle='--',
                    label=f'Annual Hours ({annual_hours_value:.0f})')

        plt.title(f'Allocated Run Hours vs. Annual Hours at: {asset}')
        plt.xlabel('Year')
        plt.ylabel('Hours')
        plt.xticks(rotation=45)
        plt.legend()
        plt.grid(axis='y', alpha=0.75)
        plt.tight_layout()

        plt.savefig(save_dir / f"{asset}_run_hours.png")
        plt.close()
from src.data_io.reader import load_json
from src.models.transformations import *
from src.visualization.plots import *

plan_df = load_json("allocation_plan")
rates_df = load_json("asset_rates")
uptime_df = load_json("asset_uptime")
orders_df = load_json("orders")
sku_df = load_json("skus")

uptime_df = format_uptime(uptime_df)
orders_df = format_orders(orders_df, sku_df)
rates_df = format_rates(rates_df, sku_df)
final_plan_df = format_plan(plan_df, orders_df, rates_df)

pca = planned_capacity_analysis(final_plan_df, uptime_df)
plot_run_hours_vs_capacity(pca)
plot_batch_sizes(orders_df)
plot_batch_service_rate(orders_df)
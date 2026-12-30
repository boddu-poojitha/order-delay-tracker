import os

import polars as pl
from sqlalchemy import create_engine, select
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import Session

engine = create_engine(os.environ["DB_URL"])

# database lo unna tables nunchi ORM classes
Base = automap_base()
Base.prepare(autoload_with=engine)
Supplier = Base.classes.suppliers
Order = Base.classes.orders
Delivery = Base.classes.deliveries

query = (
    select(Supplier.name.label("supplier"), Order.promised_date,
           Delivery.delivered_date, Delivery.extra_cost)
    .join(Order, Order.supplier_id == Supplier.id)
    .join(Delivery, Delivery.order_id == Order.id)
)

with Session(engine) as session:
    rows = [dict(row) for row in session.execute(query).mappings()]

df = pl.DataFrame(rows).with_columns(
    delay_days=(pl.col("delivered_date") - pl.col("promised_date")).dt.total_days()
)
late = pl.col("delay_days") > 0

summary = (
    df.group_by("supplier")
    .agg(
        total_orders=pl.len(),
        late_orders=late.sum(),
        late_pct=(late.mean() * 100).round(1),
        avg_late_days=pl.col("delay_days").filter(late).mean().round(1),
        extra_cost=pl.col("extra_cost").sum(),
    )
    .sort("late_pct", descending=True)
)

pl.Config.set_tbl_formatting("ASCII_MARKDOWN")
print(summary)
summary.write_csv("supplier_summary.csv")
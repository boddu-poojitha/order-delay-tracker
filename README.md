# Order Delay Tracker

Analyses supplier delivery delays using Python, PostgreSQL, SQLAlchemy and Polars.
The data is randomly generated sample data, not real company data.

## Findings
- 117 of 200 orders (58.5%) were delivered late.
- Delta Supplies was late on 80.9% of orders, 8.5 days on average for late orders.
- Delta Supplies accounted for about 54% of total extra cost.

## Recommendation
Review lead times with Delta Supplies first, and consider moving urgent orders
to Alpha Steel, which had the lowest late rate (35.3%). Check price and
capacity before moving orders.

## How to run
1. Create a PostgreSQL database named `order_tracker`.
2. Set the `DB_URL` environment variable.
3. `uv run setup_db.py`
4. `uv run analyze.py`

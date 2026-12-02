# Dataset contract and data dictionary

## Source

Olist Brazilian E-Commerce Public Dataset, distributed through Kaggle. Download and extract the original CSV files into `data/raw/olist/`. Do not commit the raw files.

## Required files

| File | Required columns | Purpose |
|---|---|---|
| `olist_orders_dataset.csv` | `order_id`, `order_purchase_timestamp`, `order_status` | Order timestamp and status |
| `olist_order_items_dataset.csv` | `order_id`, `order_item_id`, `product_id` | Item-level records |
| `olist_products_dataset.csv` | `product_id`, `product_category_name` | Product category mapping |

Additional source tables such as customers, payments, reviews, sellers, and geolocation can be incorporated in later analyses after their joins and missingness are validated.

## Derived output: daily_category_demand.csv

| Column | Definition |
|---|---|
| `date` | UTC purchase timestamp converted to a timezone-naive calendar date |
| `category` | Product category, with missing values represented as `unknown` |
| `demand_units` | Count of order-item rows for the category and date |
| `unique_orders` | Distinct orders represented in that category/date group |

## Important interpretation notes

- This target measures observed purchased order items, not latent customer demand.
- The baseline includes all order statuses. Cancellation and delivery-status sensitivity analyses should be reported separately.
- The source dataset is historical and does not represent current Amazon demand.
- Product categories and marketplace behavior may be specific to Olist's Brazilian context.
- Category names can require translation using the dataset's category translation table if human-readable English labels are desired.
- Validate duplicate keys, join cardinality, null rates, date coverage, and category coverage before reporting findings.

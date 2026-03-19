USE inventory_optimizer;

-- 1. Get our Anchor Product (Top Seller)
CREATE OR REPLACE VIEW v_star_anchor AS
SELECT Description FROM sku_profile WHERE abc_class = 'A' ORDER BY total_revenue DESC LIMIT 1;

-- 2. Prepare the Targets for the Python Engine
CREATE OR REPLACE VIEW v_strategy_input AS
SELECT 
    StockCode,
    Description,
    Price,
    days_since_last_sale,
    total_revenue,
    ROUND((total_revenue * 0.20) * (days_since_last_sale / 365), 2) AS storage_waste_cost
FROM sku_profile
WHERE abc_class = 'C' AND xyz_class = 'Z' AND is_dead = 1;
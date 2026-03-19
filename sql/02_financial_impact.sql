-- ---------------------------------------------------------
-- Description: Creates views for financial impact analysis
-- and bundling opportunities.
-- ---------------------------------------------------------

USE inventory_optimizer;

-- 1. View to calculate 'Storage Bleed' for Dead Stock
CREATE OR REPLACE VIEW v_financial_impact AS
SELECT 
    StockCode,
    Description,
    Price,
    total_revenue,
    days_since_last_sale,
    -- 20% annual carrying cost
    ROUND((total_revenue * 0.20) * (days_since_last_sale / 365), 2) AS storage_waste_cost,
    -- Potential recovery cash (15% discount liquidation)
    ROUND(total_revenue * 0.85, 2) AS potential_recovery_cash
FROM sku_profile
WHERE abc_class = 'C' AND xyz_class = 'Z' AND is_dead = 1;

-- 2. View to identify top-selling 'Anchor' products for bundles
CREATE OR REPLACE VIEW v_bundle_anchors AS
SELECT StockCode, Description, total_revenue
FROM sku_profile
WHERE abc_class = 'A'
ORDER BY total_revenue DESC
LIMIT 5;
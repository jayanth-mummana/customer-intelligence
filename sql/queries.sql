-- =====================================
-- CUSTOMER SEGMENTATION ANALYSIS
-- =====================================

SELECT
    customer_segment,
    COUNT(DISTINCT customer_id) AS customer_count,
    ROUND(AVG(total_spend), 2) AS avg_spend,
    ROUND(AVG(promo_dependency), 2) AS avg_promo_dependency
FROM customer_intelligence
GROUP BY customer_segment;


-- =====================================
-- PREMIUM CUSTOMER ANALYSIS
-- =====================================

SELECT
    age_group,
    COUNT(DISTINCT customer_id) AS premium_customers,
    ROUND(AVG(total_spend), 2) AS avg_spend
FROM customer_intelligence
WHERE customer_segment = 'Premium'
GROUP BY age_group
ORDER BY avg_spend DESC;


-- =====================================
-- DISCOUNT DEPENDENCY ANALYSIS
-- =====================================

SELECT
    category,
    ROUND(AVG(promo_dependency), 2) AS avg_promo_dependency,
    ROUND(SUM(purchase_amount_usd), 2) AS revenue
FROM customer_intelligence
GROUP BY category
ORDER BY avg_promo_dependency DESC;


-- =====================================
-- DISENGAGED CUSTOMER ANALYSIS
-- =====================================

SELECT
    customer_id,
    avg_review_rating,
    retention_score,
    margin_risk
FROM customer_intelligence
WHERE customer_segment = 'Disengaged'
ORDER BY margin_risk DESC;


-- =====================================
-- REVENUE INTELLIGENCE
-- =====================================

SELECT
    location,
    ROUND(SUM(purchase_amount_usd), 2) AS total_revenue,
    ROUND(AVG(avg_order_value), 2) AS avg_order_value
FROM customer_intelligence
GROUP BY location
ORDER BY total_revenue DESC;


-- =====================================
-- BEHAVIORAL ANALYTICS
-- =====================================

SELECT
    customer_segment,
    ROUND(AVG(category_diversity), 2) AS avg_category_diversity,
    ROUND(AVG(cross_sell_potential), 2) AS avg_cross_sell_potential,
    ROUND(AVG(subscription_probability), 2) AS avg_subscription_probability
FROM customer_intelligence
GROUP BY customer_segment;


-- =====================================
-- OPERATIONAL TARGETING
-- =====================================

SELECT
    customer_id,
    customer_segment,
    total_spend,
    subscription_probability
FROM customer_intelligence
WHERE
    customer_segment = 'Premium'
    AND subscription_probability > 0.60
ORDER BY total_spend DESC;
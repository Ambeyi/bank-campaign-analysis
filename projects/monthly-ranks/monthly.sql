WITH rates AS (
    SELECT month, records, subscriptions,
           1.0 * subscriptions / records AS response_rate,
           1.0 * subscriptions / NULLIF(SUM(subscriptions) OVER (), 0) AS subscription_share,
           1.0 * SUM(subscriptions) OVER () / SUM(records) OVER () AS pooled_rate
    FROM monthly
), ranked AS (
    SELECT *, RANK() OVER (ORDER BY response_rate DESC) AS rate_rank,
              RANK() OVER (ORDER BY subscriptions DESC) AS volume_rank
    FROM rates
)
SELECT month, records, subscriptions, response_rate, subscription_share,
       100 * (response_rate - pooled_rate) AS gap_pp,
       rate_rank, volume_rank, volume_rank - rate_rank AS rank_gap
FROM ranked ORDER BY rate_rank, month;

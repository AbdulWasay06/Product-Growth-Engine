import pandas as pd
import duckdb

# 1. Load your generated data
users = pd.read_csv('users_table.csv')
events = pd.read_csv('events_table.csv')

# 2. Write a SQL Query to see which features are popular
# This is exactly how you'd query a database at IBM or Google
sql_query = """
SELECT 
    event_type, 
    COUNT(*) as total_count,
    COUNT(DISTINCT user_id) as unique_users
FROM events
GROUP BY event_type
ORDER BY total_count DESC
"""

# 3. Execute and show results
print("--- PRODUCT FEATURE USAGE REPORT ---")
result = duckdb.query(sql_query).to_df()
print(result)


# --- NEW: RETENTION ANALYSIS ---
retention_query = """
WITH user_metrics AS (
    SELECT 
        u.user_id,
        u.is_collaborator,
        COUNT(e.event_time) as total_logins
    FROM users u
    LEFT JOIN events e ON u.user_id = e.user_id
    GROUP BY u.user_id, u.is_collaborator
)
SELECT 
    CASE WHEN is_collaborator = 1 THEN 'Collaborator' ELSE 'Normal User' END as user_group,
    AVG(total_logins) as avg_engagement_score,
    COUNT(*) as total_users
FROM user_metrics
GROUP BY is_collaborator
"""

print("\n📈 RETENTION & ENGAGEMENT BY GROUP:")
retention_result = duckdb.query(retention_query).to_df()
print(retention_result)
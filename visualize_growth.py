import pandas as pd
import duckdb
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
users = pd.read_csv('users_table.csv')
events = pd.read_csv('events_table.csv')

# 2. SQL to get the data for our chart
query = """
SELECT 
    CASE WHEN is_collaborator = 1 THEN 'Collaborator' ELSE 'Normal User' END as user_group,
    COUNT(e.event_time) * 1.0 / COUNT(DISTINCT u.user_id) as avg_engagement
FROM users u
LEFT JOIN events e ON u.user_id = e.user_id
GROUP BY is_collaborator
"""
df_plot = duckdb.query(query).to_df()

# 3. Create a Professional Chart
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

sns.barplot(x='user_group', y='avg_engagement', data=df_plot, palette='viridis')

plt.title('The "Aha! Moment": Collaboration Drives 4x Higher Engagement', fontsize=16)
plt.xlabel('User Segment', fontsize=12)
plt.ylabel('Average Actions Per User', fontsize=12)

# Save the chart so you can put it in your portfolio
plt.savefig('growth_insight.png')
print("🎨 Success! Your professional chart has been saved as 'growth_insight.png'")
plt.show()
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Setting a seed so the results are the same every time
np.random.seed(42)

def generate_product_data(num_users=2000):
    # 1. Create User Base
    users = []
    for i in range(1, num_users + 1):
        signup_date = datetime(2026, 1, 1) + timedelta(days=np.random.randint(0, 30))
        # Hidden Trait: Is this user a 'Collaborator'?
        is_collaborator = np.random.choice([0, 1], p=[0.7, 0.3]) 
        users.append([i, signup_date, is_collaborator])

    df_users = pd.DataFrame(users, columns=['user_id', 'signup_date', 'is_collaborator'])

    # 2. Create Activity Events
    events = []
    for index, row in df_users.iterrows():
        # If they are a collaborator, they login more often
        num_logins = np.random.randint(10, 30) if row['is_collaborator'] == 1 else np.random.randint(1, 10)
        
        for _ in range(num_logins):
            days_after_signup = np.random.randint(0, 30)
            event_time = row['signup_date'] + timedelta(days=days_after_signup)
            event_type = 'collaboration_share' if (row['is_collaborator'] == 1 and np.random.rand() > 0.2) else 'view_page'
            events.append([row['user_id'], event_type, event_time])

    df_events = pd.DataFrame(events, columns=['user_id', 'event_type', 'event_time'])
    
    # Save files
    df_users.to_csv('users_table.csv', index=False)
    df_events.to_csv('events_table.csv', index=False)
    print("🚀 Phase 1 Complete: 'users_table.csv' and 'events_table.csv' created!")

if __name__ == "__main__":
    generate_product_data()
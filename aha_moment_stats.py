import pandas as pd
import statsmodels.api as sm

# 1. Prepare Data
users = pd.read_csv('users_table.csv')
events = pd.read_csv('events_table.csv')

# 2. Create a 'Target' (Did they log in more than 15 times?)
# In AI terms, this is our Label (Y)
user_activity = events.groupby('user_id').size().reset_index(name='activity_count')
df = users.merge(user_activity, on='user_id')
df['is_retained'] = (df['activity_count'] > 15).astype(int)

# 3. Logistic Regression
# We want to see if 'is_collaborator' predicts 'is_retained'
X = df[['is_collaborator']]
X = sm.add_constant(X) # Adds the intercept
y = df['is_retained']

model = sm.Logit(y, X).fit()

print(model.summary())
print("\n💡 INSIGHT: If the 'is_collaborator' Coeff is positive and P>|z| is 0.000,")
print("you have statistically proven the Aha! Moment to Google.")
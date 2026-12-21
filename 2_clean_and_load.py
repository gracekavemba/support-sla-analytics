import pandas as pd
import sqlite3

df = pd.read_csv('raw_support_tickets.csv')
print(f"1. Loaded raw dataset: {len(df)} rows")

# Step 1: Remove duplicate ticket_ids (keep the first occurrence)
df = df.drop_duplicates(subset=['ticket_id'], keep='first').copy()
print(f"2. After removing duplicates: {len(df)} rows")

# Step 2: Standardize messy category names (strip spaces + Title Case)
df['category'] = df['category'].str.strip().str.title()
# Fix 'Api Integration' back to proper acronym 'API Integration'
df['category'] = df['category'].replace({'Api Integration': 'API Integration'})

# Step 3: Fix corrupted negative resolution times
negative_count = (df['resolution_hours'] < 0).sum()
df['resolution_hours'] = df['resolution_hours'].abs()
print(f"3. Fixed {negative_count} negative resolution time entries")

# Step 4: Parse timestamps & extract time features for trend analysis
df['created_at'] = pd.to_datetime(df['created_at'])
df['created_month'] = df['created_at'].dt.strftime('%Y-%m')
df['day_of_week'] = df['created_at'].dt.day_name()
df['hour_of_day'] = df['created_at'].dt.hour

# Step 5: Business Logic - Define SLA Deadlines (in hours) & flag breaches
sla_targets = {
    'Critical': 4.0,
    'High': 12.0,
    'Medium': 24.0,
    'Low': 48.0
}

df['sla_target_hours'] = df['priority'].map(sla_targets)
df['sla_status'] = df.apply(
    lambda row: 'Met SLA' if row['resolution_hours'] <= row['sla_target_hours'] else 'Breached SLA',
    axis=1
)

# Step 6: Save clean CSV for Tableau Public
df.to_csv('clean_support_tickets.csv', index=False)

# Step 7: Load clean data into a SQLite database for SQL querying
conn = sqlite3.connect('support_ops.db')
df.to_sql('tickets', conn, if_exists='replace', index=False)
conn.close()

print("4. Success! Saved 'clean_support_tickets.csv' and loaded table 'tickets' into 'support_ops.db'.")
print("\nQuick SLA Summary:")
print(df['sla_status'].value_counts(normalize=True).mul(100).round(1).astype(str) + '%')

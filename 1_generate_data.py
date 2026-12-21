import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

n_rows = 5000

categories = ['Billing', 'Technical Bug', 'Account Access', 'Feature Request', 'API Integration']
messy_categories = ['Billing', 'billing ', 'TECHNICAL BUG', 'Technical Bug', 'Account Access', 'account access', 'Feature Request', 'API Integration']
priorities = ['Low', 'Medium', 'High', 'Critical']
regions = ['North America', 'Europe', 'Africa', 'Asia-Pacific']
channels = ['Live Chat', 'Email', 'Phone', 'Web Portal']
agents = ['Grace N.', 'David K.', 'Sarah M.', 'Brian O.', 'Elena R.', 'Liam T.']

start_date = datetime(2026, 1, 1)

data = []
for i in range(1, n_rows + 1):
    ticket_id = f"TCK-{10000 + i}"
    created_at = start_date + timedelta(
        days=random.randint(0, 330),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )
    
    priority = np.random.choice(priorities, p=[0.30, 0.40, 0.20, 0.10])
    category = random.choice(messy_categories)
    region = np.random.choice(regions, p=[0.40, 0.30, 0.15, 0.15])
    channel = random.choice(channels)
    agent = random.choice(agents)
    
    # Realistic response & resolution times based on priority
    if priority == 'Critical':
        first_response_mins = random.randint(5, 90)
        resolution_hours = round(random.uniform(0.5, 8.0), 2)
    elif priority == 'High':
        first_response_mins = random.randint(15, 240)
        resolution_hours = round(random.uniform(2.0, 24.0), 2)
    elif priority == 'Medium':
        first_response_mins = random.randint(30, 600)
        resolution_hours = round(random.uniform(4.0, 48.0), 2)
    else:
        first_response_mins = random.randint(60, 1440)
        resolution_hours = round(random.uniform(12.0, 72.0), 2)
        
    # Intentionally inject a few corrupted negative resolution times (system clock glitches)
    if random.random() < 0.015:
        resolution_hours = -abs(resolution_hours)
        
    # Customer Satisfaction (CSAT 1-5), correlated with faster resolution + 15% missing (no survey reply)
    if random.random() < 0.15:
        csat = np.nan
    else:
        if resolution_hours < 6:
            csat = np.random.choice([4, 5], p=[0.3, 0.7])
        elif resolution_hours < 24:
            csat = np.random.choice([3, 4, 5], p=[0.2, 0.5, 0.3])
        else:
            csat = np.random.choice([1, 2, 3, 4], p=[0.3, 0.3, 0.3, 0.1])
            
    data.append([
        ticket_id, created_at.strftime('%Y-%m-%d %H:%M:%S'),
        category, priority, region, channel, agent,
        first_response_mins, resolution_hours, csat
    ])

columns = [
    'ticket_id', 'created_at', 'category', 'priority', 'region',
    'channel', 'agent_name', 'first_response_mins', 'resolution_hours', 'csat_score'
]

df = pd.DataFrame(data, columns=columns)

# Intentionally inject 75 duplicate rows to simulate webhook retries
duplicates = df.sample(n=75, random_state=42)
df_messy = pd.concat([df, duplicates], ignore_index=True)

df_messy.to_csv('raw_support_tickets.csv', index=False)
print(f"Success! Generated raw_support_tickets.csv with {len(df_messy)} rows.")

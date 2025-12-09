import pandas as pd
import numpy as np
import random

# Set random seed for reproducibility
np.random.seed(42)

# Define categories
platforms = ['Zepto', 'JioMart', 'Blinkit', 'Swiggy Instamart', 'Amazon Fresh']
cities = ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Pune', 'Kolkata']
review_texts_positive = [
    "Delivery was super fast!", "Great service, very polite.", "Fresh vegetables, loved it!", 
    "Excellent packaging.", "Will order again.", "Smooth experience.", "Got a good discount.",
    "Order delivered on time.", "Everything perfect."
]
review_texts_neutral = [
    "Okay service.", "Delivery was average.", "Not bad, but could be faster.", 
    "Vegetables were okay.", "Packaging was decent."
]
review_texts_negative = [
    "Items were missing.", "Delivery agent was rude.", "Late delivery, not happy.", 
    "Too many unavailable items.", "Damaged items received.", "Worst experience ever.",
    "Customer support not helpful.", "Wrong items delivered."
]

accuracy_statuses = ['Perfect', 'Missing Items', 'Wrong Items', 'Damaged Items']
order_types = ['Grocery', 'Pharmacy', 'Electronics', 'Personal Care', 'Snacks']

# Generate Data
num_records = 3000

def get_review_and_sentiment(rating):
    if rating >= 4:
        return np.random.choice(review_texts_positive), 'Positive'
    elif rating == 3:
        return np.random.choice(review_texts_neutral), 'Neutral'
    else:
        return np.random.choice(review_texts_negative), 'Negative'

data = {
    'Order_ID': [f'ORD-{10000+i}' for i in range(num_records)],
    'Customer_Name': [f'Customer_{i}' for i in range(num_records)],
    'Platform': np.random.choice(platforms, num_records),
    'City': np.random.choice(cities, num_records),
    'Order_Value': np.random.randint(150, 5000, num_records),
    'Delivery_Time_Min': np.random.normal(30, 15, num_records).astype(int), # Mean 30, std 15
    'Rating': np.random.choice([1, 2, 3, 4, 5], num_records, p=[0.1, 0.1, 0.2, 0.35, 0.25]),
    'Order_Accuracy': np.random.choice(accuracy_statuses, num_records, p=[0.75, 0.1, 0.1, 0.05]),
    'Product_Availability': np.random.choice(['Yes', 'No'], num_records, p=[0.88, 0.12]),
    'Discount_Avail': np.random.choice(['Yes', 'No'], num_records),
    'Order_Type': np.random.choice(order_types, num_records)
}

# Create DataFrame
df = pd.DataFrame(data)

# Ensure delivery time is positive
df['Delivery_Time_Min'] = df['Delivery_Time_Min'].apply(lambda x: max(10, x))

# Apply sentiment and review text based on rating
df[['Review_Text', 'Sentiment']] = df.apply(
    lambda row: pd.Series(get_review_and_sentiment(row['Rating'])), axis=1
)

# Slight adjustment: If delivery time is very high, lower the rating
mask_late = df['Delivery_Time_Min'] > 60
df.loc[mask_late, 'Rating'] = df.loc[mask_late, 'Rating'].apply(lambda x: min(x, 2))
df.loc[mask_late, ['Review_Text', 'Sentiment']] = df.loc[mask_late].apply(
    lambda row: pd.Series(get_review_and_sentiment(row['Rating'])), axis=1
)

# Save to CSV
csv_path = 'delivery_agent_reviews.csv'
df.to_csv(csv_path, index=False)

print(f"Dataset generated at {csv_path}")

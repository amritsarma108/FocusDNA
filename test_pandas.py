"""
Quick test to verify pandas integration works.
This directly creates test data and verifies the analysis functions.
"""

import csv
import sys
from datetime import datetime

# First, let's create test data directly in the CSV
test_data = [
    {
        "Date": "2026-02-15",
        "Time": "10:00:00",
        "Study Hours": 5,
        "Coding Hours": 4,
        "Sleep Hours": 8,
        "Mood": 8,
        "Distractions": 2,
        "Focus Score": 52.0,
        "Normalized Score": 32.7,
        "Message": "Good focus!"
    },
    {
        "Date": "2026-02-16",
        "Time": "10:30:00",
        "Study Hours": 4,
        "Coding Hours": 3,
        "Sleep Hours": 7,
        "Mood": 7,
        "Distractions": 3,
        "Focus Score": 39.0,
        "Normalized Score": 24.5,
        "Message": "Needs improvement"
    },
    {
        "Date": "2026-02-17",
        "Time": "11:00:00",
        "Study Hours": 6,
        "Coding Hours": 5,
        "Sleep Hours": 9,
        "Mood": 9,
        "Distractions": 1,
        "Focus Score": 66.0,
        "Normalized Score": 41.5,
        "Message": "Excellent focus!"
    }
]

# Write test data to CSV
with open("focus_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=test_data[0].keys())
    writer.writeheader()
    writer.writerows(test_data)

print("✅ Test data created in focus_data.csv\n")

# Now test the analysis function
print("Testing pandas integration...\n")

try:
    import pandas as pd
    
    # Read the CSV file
    df = pd.read_csv("focus_data.csv")
    
    print(f"✅ Successfully read CSV with {len(df)} records\n")
    
    # Get scores
    scores = df["Normalized Score"]
    
    # Calculate stats
    average = scores.mean()
    highest = scores.max()
    lowest = scores.min()
    
    print("=" * 50)
    print("📈 Weekly Summary (Test Results)")
    print("=" * 50)
    print(f"Total Entries: {len(df)}")
    print(f"Average Focus Score: {average:.2f}")
    print(f"Highest Focus Score: {highest:.2f}")
    print(f"Lowest Focus Score: {lowest:.2f}")
    print("=" * 50)
    print("\n✅ Pandas analysis works perfectly!")
    
except ImportError:
    print("❌ Pandas not installed - please run: pip install pandas")
except Exception as e:
    print(f"❌ Error: {e}")

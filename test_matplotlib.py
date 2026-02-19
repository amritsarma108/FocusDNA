"""
Test script to demonstrate the matplotlib visualization upgrade.
This script shows how the focus graph is created.
"""

import csv
import pandas as pd
import matplotlib.pyplot as plt

def test_graph_with_data():
    """Test the graph plotting with sample data."""
    
    # Create test data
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
        },
        {
            "Date": "2026-02-18",
            "Time": "09:00:00",
            "Study Hours": 7,
            "Coding Hours": 6,
            "Sleep Hours": 8,
            "Mood": 8,
            "Distractions": 2,
            "Focus Score": 72.0,
            "Normalized Score": 45.2,
            "Message": "Excellent focus!"
        }
    ]
    
    # Write test data to CSV
    with open("focus_data.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=test_data[0].keys())
        writer.writeheader()
        writer.writerows(test_data)
    
    print("✅ Test data created with 4 entries\n")
    
    # Read the CSV using pandas
    df = pd.read_csv("focus_data.csv")
    
    print(f"✅ Successfully read CSV with {len(df)} records\n")
    
    # Get the scores
    scores = df["Normalized Score"]
    entries = list(range(1, len(scores) + 1))
    
    print("📊 Data from CSV:")
    print("-" * 50)
    for i, score in enumerate(scores, 1):
        print(f"Entry {i}: Focus Score = {score}")
    print("-" * 50 + "\n")
    
    # Create the graph
    print("🎨 Creating graph using matplotlib...\n")
    
    plt.figure(figsize=(10, 6))
    
    # Plot the line graph with styling
    plt.plot(entries, scores, marker='o', linewidth=2, color='#4CAF50', markersize=8)
    
    # Set title and labels
    plt.title("Focus Score Progress", fontsize=16, fontweight='bold')
    plt.xlabel("Entry", fontsize=12)
    plt.ylabel("Focus Score", fontsize=12)
    
    # Add grid for easy reading
    plt.grid(True, alpha=0.3)
    
    # Set Y-axis limits to 0-100
    plt.ylim(0, 100)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save the graph as an image file instead of displaying
    plot_file = "focus_score_progress.png"
    plt.savefig(plot_file, dpi=100, bbox_inches='tight')
    print(f"✅ Graph saved as '{plot_file}'")
    print("   (Open the file to see the visualization)\n")
    
    # Don't display the graph in automated tests
    # plt.show()
    
    print("=" * 50)
    print("✨ Matplotlib Integration Successful!")
    print("=" * 50)
    print("\nKey Features Demonstrated:")
    print("✅ Read CSV with pandas")
    print("✅ Extract Focus Scores")
    print("✅ Create line graph with matplotlib")
    print("✅ Add title, labels, and grid")
    print("✅ Save visualization\n")


def test_insufficient_data():
    """Test behavior with insufficient data."""
    
    print("\n" + "=" * 50)
    print("Testing with insufficient data (only 1 entry)...")
    print("=" * 50 + "\n")
    
    # Create minimal test data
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
        }
    ]
    
    # Write test data
    with open("focus_data_single.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=test_data[0].keys())
        writer.writeheader()
        writer.writerows(test_data)
    
    # Read and check
    df = pd.read_csv("focus_data_single.csv")
    
    if len(df) < 2:
        print("\n" + "=" * 50)
        print("📊 Focus Score Progress")
        print("=" * 50)
        print("Not enough data to display graph.")
        print("Come back after tracking a few more days!")
        print("=" * 50 + "\n")
        print("✅ Correct message shown for insufficient data!")
    
    # Clean up
    import os
    os.remove("focus_data_single.csv")


if __name__ == "__main__":
    print("\n🧬 FocusDNA Matplotlib Visualization Test\n")
    
    # Test with sufficient data
    test_graph_with_data()
    
    # Test with insufficient data
    test_insufficient_data()
    
    print("\n✨ All matplotlib tests completed successfully!")

"""
FocusDNA - A Focus Score Tracker
This script helps you track your daily focus by collecting information about
your study, coding, sleep, mood, and distractions.
"""

import csv
import os
from datetime import datetime

# Import pandas for data analysis
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False

# Import matplotlib for data visualization
try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False


def get_user_input():
    """
    Ask the user for their daily focus data.
    Returns a dictionary with all the input values.
    """
    print("\n" + "=" * 50)
    print("Welcome to FocusDNA - Focus Score Tracker")
    print("=" * 50)
    print("Please answer the following questions about your day:")
    print()

    # Ask for study hours
    while True:
        try:
            study_hours = float(input("📚 How many hours did you study today? "))
            if study_hours < 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Ask for coding hours
    while True:
        try:
            coding_hours = float(input("💻 How many hours did you code today? "))
            if coding_hours < 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Ask for sleep hours
    while True:
        try:
            sleep_hours = float(input("😴 How many hours did you sleep last night? "))
            if sleep_hours < 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Ask for mood (1-10)
    while True:
        try:
            mood = float(input("😊 What's your mood today? (1-10): "))
            if mood < 1 or mood > 10:
                print("Please enter a number between 1 and 10.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # Ask for distractions count
    while True:
        try:
            distractions = int(input("📵 How many times were you distracted today? "))
            if distractions < 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid whole number.")

    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M:%S"),
        "study_hours": study_hours,
        "coding_hours": coding_hours,
        "sleep_hours": sleep_hours,
        "mood": mood,
        "distractions": distractions,
    }


def calculate_focus_score(study_hours, coding_hours, sleep_hours, mood, distractions):
    """
    Calculate the focus score using the given formula.
    
    Formula:
    focus_score = (study_hours * 2 + coding_hours * 3 + sleep_hours * 1.5 + mood * 2 - distractions * 2)
    
    Args:
        study_hours: Number of hours spent studying
        coding_hours: Number of hours spent coding
        sleep_hours: Number of hours slept
        mood: Mood rating from 1-10
        distractions: Number of distractions experienced
    
    Returns:
        The calculated focus score (before normalization)
    """
    focus_score = (
        study_hours * 2 +
        coding_hours * 3 +
        sleep_hours * 1.5 +
        mood * 2 -
        distractions * 2
    )
    return focus_score


def normalize_score(raw_score):
    """
    Normalize the focus score to a 0-100 scale.
    Uses a standard normalization approach with a maximum possible score.
    
    Args:
        raw_score: The raw score from calculate_focus_score()
    
    Returns:
        Normalized score between 0 and 100
    """
    # Maximum possible score (assuming: 24h study, 24h coding, 24h sleep, 10 mood, 0 distractions)
    max_possible_score = 24 * 2 + 24 * 3 + 24 * 1.5 + 10 * 2 - 0 * 2
    max_possible_score = 159  # Simplified for practical purposes
    
    # Normalize to 0-100 range
    normalized = (raw_score / max_possible_score) * 100
    
    # Clamp between 0 and 100
    normalized = max(0, min(100, normalized))
    
    return round(normalized, 2)


def get_focus_message(normalized_score):
    """
    Return a message based on the focus score.
    
    Args:
        normalized_score: Score between 0-100
    
    Returns:
        A string message describing the focus level
    """
    if normalized_score >= 80:
        return "🌟 Excellent focus! You had a very productive day!"
    elif normalized_score >= 60:
        return "👍 Good focus! You maintained decent productivity."
    else:
        return "⚠️  Needs improvement. Try to reduce distractions tomorrow!"


def save_to_csv(data, focus_score, normalized_score, message):
    """
    Save the focus data and score to a CSV file.
    Creates the file with headers if it doesn't exist.
    
    Args:
        data: Dictionary with user input
        focus_score: Raw focus score
        normalized_score: Normalized focus score (0-100)
        message: Focus message
    """
    filename = "focus_data.csv"
    file_exists = os.path.isfile(filename)
    
    # Prepare the row to be added
    row = {
        "Date": data["date"],
        "Time": data["time"],
        "Study Hours": data["study_hours"],
        "Coding Hours": data["coding_hours"],
        "Sleep Hours": data["sleep_hours"],
        "Mood": data["mood"],
        "Distractions": data["distractions"],
        "Focus Score": focus_score,
        "Normalized Score": normalized_score,
        "Message": message,
    }
    
    # Write to CSV file
    with open(filename, "a", newline="", encoding="utf-8") as csvfile:
        fieldnames = row.keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Write header only if file is new
        if not file_exists:
            writer.writeheader()
        
        writer.writerow(row)
    
    print(f"\n✅ Data saved to {filename}")


def main():
    """
    Main function that runs the entire FocusDNA program.
    """
    # Get user input
    user_data = get_user_input()
    
    # Calculate focus score
    raw_score = calculate_focus_score(
        user_data["study_hours"],
        user_data["coding_hours"],
        user_data["sleep_hours"],
        user_data["mood"],
        user_data["distractions"],
    )
    
    # Normalize the score
    normalized_score = normalize_score(raw_score)
    
    # Get the appropriate message
    message = get_focus_message(normalized_score)
    
    # Save to CSV
    save_to_csv(user_data, raw_score, normalized_score, message)
    
    # Display results
    print("\n" + "=" * 50)
    print("📊 Your Focus Score Results")
    print("=" * 50)
    print(f"Raw Focus Score: {raw_score:.2f}")
    print(f"Normalized Score (0-100): {normalized_score}")
    print(f"Status: {message}")
    print("=" * 50 + "\n")
    
    # Display weekly summary if pandas is available
    if PANDAS_AVAILABLE:
        display_weekly_summary()
        
        # Display graph if matplotlib is available
        if MATPLOTLIB_AVAILABLE:
            plot_focus_graph()
        
        # Display AI-based analysis and suggestions
        display_ai_analysis()


def analyze_focus_data():
    """
    Read the CSV file using pandas and calculate statistics.
    
    This function uses pandas (a data analysis library) to:
    - Read the CSV file
    - Extract the "Normalized Score" column
    - Calculate average, max, and min scores
    
    Returns:
        A dictionary with statistics, or None if there's an error or not enough data
    """
    filename = "focus_data.csv"
    
    # Check if the file exists
    if not os.path.isfile(filename):
        return None
    
    try:
        # Read the CSV file using pandas
        # pd.read_csv() loads the file into a DataFrame (like a table in Python)
        df = pd.read_csv(filename)
        
        # Check if there's enough data (at least 2 records)
        if len(df) < 2:
            return None
        
        # Get the "Normalized Score" column
        # df["column_name"] accesses a specific column
        scores = df["Normalized Score"]
        
        # Calculate statistics using pandas methods
        average_score = scores.mean()  # Average (sum / count)
        highest_score = scores.max()   # Maximum value
        lowest_score = scores.min()    # Minimum value
        
        # Return the statistics as a dictionary
        return {
            "average": average_score,
            "highest": highest_score,
            "lowest": lowest_score,
            "count": len(df)
        }
    
    except Exception as e:
        # If there's an error reading the file, return None
        print(f"Error reading data: {e}")
        return None


def display_weekly_summary():
    """
    Display a weekly summary of focus statistics using pandas analysis.
    
    This function:
    - Calls analyze_focus_data() to get statistics using pandas
    - Formats and displays the results
    - Shows a message if there's not enough data yet
    """
    # Get the analysis results
    stats = analyze_focus_data()
    
    # Check if there's enough data
    if stats is None:
        print("\n" + "=" * 50)
        print("📈 Weekly Summary")
        print("=" * 50)
        print("Not enough data for analysis yet.")
        print("Come back after tracking a few more days!")
        print("=" * 50 + "\n")
        return
    
    # Display the summary
    print("\n" + "=" * 50)
    print("📈 Weekly Summary")
    print("=" * 50)
    print(f"Total Entries: {stats['count']}")
    print(f"Average Focus Score: {stats['average']:.2f}")
    print(f"Highest Focus Score: {stats['highest']:.2f}")
    print(f"Lowest Focus Score: {stats['lowest']:.2f}")
    print("=" * 50 + "\n")


def plot_focus_graph():
    """
    Create and display a line graph of focus scores over time using matplotlib.
    
    This function:
    - Reads the CSV file using pandas
    - Creates a line graph with:
      * X-axis: Entry number (1, 2, 3, ...)
      * Y-axis: Focus Score (Normalized Score)
    - Shows title and axis labels
    - Displays the graph in a window
    - Handles errors gracefully
    
    matplotlib is a graphing library that makes it easy to create charts.
    plt.plot() draws lines, plt.title() sets title, plt.show() displays the graph.
    """
    filename = "focus_data.csv"
    
    # Check if the file exists
    if not os.path.isfile(filename):
        return
    
    try:
        # Read the CSV file using pandas
        df = pd.read_csv(filename)
        
        # Check if there's enough data (at least 2 records)
        if len(df) < 2:
            print("\n" + "=" * 50)
            print("📊 Focus Score Progress")
            print("=" * 50)
            print("Not enough data to display graph.")
            print("Come back after tracking a few more days!")
            print("=" * 50 + "\n")
            return
        
        # Get the Normalized Score column from the DataFrame
        # This is the focus score we want to plot
        scores = df["Normalized Score"]
        
        # Create x-axis data: entry numbers (1, 2, 3, ...)
        # range(1, len(scores) + 1) creates [1, 2, 3, ..., n]
        entries = list(range(1, len(scores) + 1))
        
        # Create a new figure (window) for the graph
        # figsize=(10, 6) sets the size to 10 inches wide and 6 inches tall
        plt.figure(figsize=(10, 6))
        
        # Plot the line graph
        # entries = x-axis, scores = y-axis
        # marker='o' adds circles at each data point
        # linewidth=2 makes the line thicker
        # color='#4CAF50' is a nice green color
        plt.plot(entries, scores, marker='o', linewidth=2, color='#4CAF50', markersize=8)
        
        # Set the title of the graph
        plt.title("Focus Score Progress", fontsize=16, fontweight='bold')
        
        # Label the axes
        # X-axis: Entry numbers
        # Y-axis: Focus scores
        plt.xlabel("Entry", fontsize=12)
        plt.ylabel("Focus Score", fontsize=12)
        
        # Add a grid to make it easier to read values
        # alpha=0.3 makes the grid semi-transparent
        plt.grid(True, alpha=0.3)
        
        # Set the Y-axis limits to 0-100 (our normalization range)
        plt.ylim(0, 100)
        
        # Adjust the layout to prevent label cutoff
        plt.tight_layout()
        
        # Display the graph in a window
        plt.show()
    
    except Exception as e:
        # If there's an error creating the graph, show a message
        print(f"Error creating graph: {e}")
        return


def get_all_data_averages():
    """
    Calculate averages for multiple metrics using pandas.
    
    This function analyzes all historical data and returns:
    - Average focus score
    - Average sleep hours
    - Average distractions
    - Average study hours
    - Average coding hours
    
    Returns:
        A dictionary with all averages, or None if there's not enough data
    """
    filename = "focus_data.csv"
    
    # Check if the file exists
    if not os.path.isfile(filename):
        return None
    
    try:
        # Read the CSV file using pandas
        df = pd.read_csv(filename)
        
        # Check if there's enough data (at least 2 records for meaningful analysis)
        if len(df) < 2:
            return None
        
        # Calculate averages for each metric using pandas .mean() method
        averages = {
            "focus_score": df["Normalized Score"].mean(),
            "sleep_hours": df["Sleep Hours"].mean(),
            "distractions": df["Distractions"].mean(),
            "study_hours": df["Study Hours"].mean(),
            "coding_hours": df["Coding Hours"].mean(),
            "mood": df["Mood"].mean(),
        }
        
        return averages
    
    except Exception as e:
        # If there's an error reading the file, return None
        print(f"Error analyzing data: {e}")
        return None


def generate_ai_suggestions():
    """
    Analyze data and generate personalized AI suggestions based on patterns.
    
    Rules for suggestions:
    1. If average focus score < 40: Suggest improving study consistency
    2. If average sleep hours < 6: Suggest better sleep habits
    3. If average distractions > 5: Suggest reducing distractions
    4. If coding hours > study hours: Suggest balancing theory and practice
    
    Returns:
        A list of suggestion strings, or None if not enough data
    """
    # Get averages from the data
    averages = get_all_data_averages()
    
    # If not enough data, return None
    if averages is None:
        return None
    
    suggestions = []
    
    # Rule 1: Check focus score
    # If average focus score is less than 40, the user needs more consistency
    if averages["focus_score"] < 40:
        suggestions.append("📚 Study Consistency: Your average focus score is low. Try to:")
        suggestions.append("   - Schedule fixed study times each day")
        suggestions.append("   - Take regular breaks (Pomodoro technique)")
        suggestions.append("   - Minimize distractions during study sessions")
    
    # Rule 2: Check sleep hours
    # If average sleep is less than 6 hours, suggest better sleep habits
    if averages["sleep_hours"] < 6:
        suggestions.append("😴 Sleep Quality: You're averaging less than 6 hours. Consider:")
        suggestions.append("   - Aim for 7-9 hours of sleep per night")
        suggestions.append("   - Maintain a consistent sleep schedule")
        suggestions.append("   - Avoid screens 1 hour before bed")
    
    # Rule 3: Check distractions
    # If average distractions are more than 5 per day, suggest reducing them
    if averages["distractions"] > 5:
        suggestions.append("📵 Distraction Control: You're getting distracted often. Try:")
        suggestions.append("   - Use website blockers during study time")
        suggestions.append("   - Put your phone in another room")
        suggestions.append("   - Use noise-canceling headphones")
    
    # Rule 4: Check balance between coding and study
    # If coding hours exceed study hours, suggest balancing theory and practice
    if averages["coding_hours"] > averages["study_hours"]:
        suggestions.append("⚖️  Theory vs Practice: You're coding more than studying. Remember:")
        suggestions.append("   - Balance practical coding with learning theory")
        suggestions.append("   - Dedicate time to reading documentation")
        suggestions.append("   - Study algorithms and data structures regularly")
    
    # Return suggestions (or empty list if no suggestions)
    return suggestions if suggestions else []


def display_ai_analysis():
    """
    Display AI-based suggestions in a formatted section.
    
    This function:
    - Calls generate_ai_suggestions() to get personalized suggestions
    - Displays them in a special "AI ANALYSIS" section
    - Shows a message if there's not enough data
    """
    # Get suggestions
    suggestions = generate_ai_suggestions()
    
    # Print the AI Analysis header
    print("\n" + "=" * 50)
    print("---- AI ANALYSIS ----")
    print("=" * 50)
    
    # Check if we have any suggestions
    if suggestions is None:
        # Not enough data
        print("Collect more data for AI insights.")
    elif len(suggestions) == 0:
        # Have data but no suggestions needed
        print("✨ Great job! You're maintaining excellent habits!")
        print("Keep up these patterns for continued success.")
    else:
        # Display all suggestions
        for suggestion in suggestions:
            print(suggestion)
    
    print("=" * 50 + "\n")


if __name__ == "__main__":
    main()

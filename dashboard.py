"""
FocusDNA - AI Productivity Dashboard
A Streamlit dashboard for visualizing focus tracking data and AI suggestions.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import os
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
import numpy as np


# Set page configuration for better appearance
st.set_page_config(
    page_title="FocusDNA Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_data
def load_data():
    """
    Load focus data from CSV file.
    Cached to avoid reloading on every rerun.
    
    Returns:
        pandas DataFrame if file exists, None otherwise
    """
    # Try multiple possible paths for the CSV file
    possible_paths = [
        "focus_data.csv",  # Current directory
        os.path.join(os.path.dirname(__file__), "focus_data.csv"),  # Script directory
    ]
    
    for filename in possible_paths:
        if os.path.isfile(filename):
            try:
                # Read the CSV file using pandas
                df = pd.read_csv(filename)
                
                # Check if there's any data
                if len(df) == 0:
                    return None
                
                return df
            except Exception as e:
                st.error(f"Error loading data: {e}")
                return None
    
    # If we get here, file not found
    return None


def calculate_metrics(df):
    """
    Calculate key metrics from the focus data.
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        Dictionary with metric values
    """
    metrics = {
        "avg_focus_score": df["Normalized Score"].mean(),
        "max_focus_score": df["Normalized Score"].max(),
        "min_focus_score": df["Normalized Score"].min(),
        "total_entries": len(df),
        "avg_sleep_hours": df["Sleep Hours"].mean(),
        "avg_distractions": df["Distractions"].mean(),
        "avg_study_hours": df["Study Hours"].mean(),
        "avg_coding_hours": df["Coding Hours"].mean(),
        "avg_mood": df["Mood"].mean(),
    }
    return metrics


def display_metric_cards(metrics):
    """
    Display key metrics in card format using columns.
    
    Args:
        metrics: Dictionary with metric values
    """
    # Create three columns for metric cards
    col1, col2, col3 = st.columns(3)
    
    # Card 1: Average Focus Score
    with col1:
        st.metric(
            label="📊 Average Focus Score",
            value=f"{metrics['avg_focus_score']:.2f}",
            delta=None,
            delta_color="normal"
        )
    
    # Card 2: Highest Focus Score
    with col2:
        st.metric(
            label="🏆 Highest Focus Score",
            value=f"{metrics['max_focus_score']:.2f}",
            delta=None,
            delta_color="normal"
        )
    
    # Card 3: Lowest Focus Score
    with col3:
        st.metric(
            label="📉 Lowest Focus Score",
            value=f"{metrics['min_focus_score']:.2f}",
            delta=None,
            delta_color="normal"
        )


def create_focus_score_chart(df):
    """
    Create a line chart showing focus score progression over time.
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        plotly figure object
    """
    # Create a line chart using Plotly
    # X-axis: Entry number, Y-axis: Focus Score
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=list(range(1, len(df) + 1)),
        y=df["Normalized Score"],
        mode='lines+markers',
        name='Focus Score',
        line=dict(color='#4CAF50', width=3),
        marker=dict(size=8)
    ))
    
    # Update layout for better appearance
    fig.update_layout(
        title="Focus Score Progress Over Time",
        xaxis_title="Entry Number",
        yaxis_title="Focus Score (0-100)",
        hovermode='x unified',
        template='plotly_white',
        height=400,
        yaxis=dict(range=[0, 100])
    )
    
    return fig


def create_habits_chart(df):
    """
    Create a bar chart showing average study, coding, and sleep hours.
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        plotly figure object
    """
    # Calculate averages for habit metrics
    habits = {
        'Study Hours': df["Study Hours"].mean(),
        'Coding Hours': df["Coding Hours"].mean(),
        'Sleep Hours': df["Sleep Hours"].mean()
    }
    
    # Create a bar chart using Plotly
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=list(habits.keys()),
        y=list(habits.values()),
        marker_color=['#2196F3', '#FF9800', '#9C27B0'],
        text=[f'{v:.2f}h' for v in habits.values()],
        textposition='auto'
    ))
    
    # Update layout for better appearance
    fig.update_layout(
        title="Average Daily Habits",
        xaxis_title="Habit",
        yaxis_title="Hours",
        hovermode='x unified',
        template='plotly_white',
        height=400,
        showlegend=False
    )
    
    return fig


def generate_ai_suggestions_dashboard(df):
    """
    Generate personalized AI suggestions based on data analysis.
    
    This function uses the same rule-based logic as the CLI version:
    - If avg focus score < 40: Suggest studying consistently
    - If avg sleep hours < 6: Suggest better sleep habits
    - If avg distractions > 5: Suggest reducing distractions
    - If coding hours > study hours: Suggest balancing theory and practice
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        List of suggestion strings
    """
    # Check if there's enough data (at least 2 records)
    if len(df) < 2:
        return None
    
    # Calculate averages
    avg_focus_score = df["Normalized Score"].mean()
    avg_sleep_hours = df["Sleep Hours"].mean()
    avg_distractions = df["Distractions"].mean()
    avg_study_hours = df["Study Hours"].mean()
    avg_coding_hours = df["Coding Hours"].mean()
    
    suggestions = []
    
    # Rule 1: Check focus score consistency
    if avg_focus_score < 40:
        suggestions.append({
            "title": "📚 Study Consistency",
            "description": "Your average focus score is low.",
            "tips": [
                "Schedule fixed study times each day",
                "Take regular breaks (Pomodoro technique)",
                "Minimize distractions during study sessions"
            ]
        })
    
    # Rule 2: Check sleep quality
    if avg_sleep_hours < 6:
        suggestions.append({
            "title": "😴 Sleep Quality",
            "description": f"You're averaging {avg_sleep_hours:.1f} hours of sleep.",
            "tips": [
                "Aim for 7-9 hours of sleep per night",
                "Maintain a consistent sleep schedule",
                "Avoid screens 1 hour before bed"
            ]
        })
    
    # Rule 3: Check distraction levels
    if avg_distractions > 5:
        suggestions.append({
            "title": "📵 Distraction Control",
            "description": f"You're getting distracted {avg_distractions:.1f} times per day.",
            "tips": [
                "Use website blockers during study time",
                "Put your phone in another room",
                "Use noise-canceling headphones"
            ]
        })
    
    # Rule 4: Check balance between coding and studying
    if avg_coding_hours > avg_study_hours:
        suggestions.append({
            "title": "⚖️ Theory vs Practice",
            "description": "You're coding more than studying.",
            "tips": [
                "Balance practical coding with learning theory",
                "Dedicate time to reading documentation",
                "Study algorithms and data structures regularly"
            ]
        })
    
    # Return suggestions or None
    return suggestions if suggestions else []


def display_ai_analysis(df):
    """
    Display AI-based suggestions in an organized format.
    
    Args:
        df: pandas DataFrame with focus data
    """
    # Generate suggestions
    suggestions = generate_ai_suggestions_dashboard(df)
    
    # Display section header
    st.subheader("🤖 AI Analysis & Suggestions")
    
    # Check if we have any suggestions
    if suggestions is None:
        st.info("Collect more data for AI insights.")
    elif len(suggestions) == 0:
        st.success("""
        ✨ **Great job!** You're maintaining excellent habits!
        Keep up these patterns for continued success.
        """)
    else:
        # Display each suggestion in an expandable container
        for suggestion in suggestions:
            with st.expander(f"{suggestion['title']} - {suggestion['description']}"):
                st.write("**Tips to improve:**")
                for tip in suggestion['tips']:
                    st.write(f"• {tip}")


def train_ml_model(df):
    """
    Train a machine learning model to predict focus scores.
    
    This function:
    - Uses LinearRegression from scikit-learn
    - Features: Study hours, Coding hours, Sleep hours, Mood, Distractions
    - Target: Normalized Score (Focus Score)
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        tuple: (trained model, feature names) or (None, None) if not enough data
    """
    # Check if there's enough data (at least 5 records for meaningful model)
    if len(df) < 5:
        return None, None
    
    try:
        # Define feature columns (what we use to predict)
        feature_columns = ["Study Hours", "Coding Hours", "Sleep Hours", "Mood", "Distractions"]
        
        # Define target column (what we want to predict)
        target_column = "Normalized Score"
        
        # Extract features and target from the DataFrame
        X = df[feature_columns].values  # Convert to numpy array
        y = df[target_column].values    # Convert to numpy array
        
        # Create and train the LinearRegression model
        # LinearRegression finds the best line to fit the data
        model = LinearRegression()
        model.fit(X, y)
        
        return model, feature_columns
    
    except Exception as e:
        st.error(f"Error training ML model: {e}")
        return None, None


def predict_next_day_score(df, model, feature_columns):
    """
    Predict the focus score for the next day.
    
    This function:
    - Takes the average of the last 3 days of data
    - Uses that as input to the trained model
    - Returns the predicted focus score
    
    Args:
        df: pandas DataFrame with focus data
        model: Trained LinearRegression model
        feature_columns: List of feature column names
    
    Returns:
        float: Predicted focus score (0-100), or None if prediction fails
    """
    try:
        # Get the last 3 days of data (or all data if less than 3 days)
        last_3_days = df.tail(3)
        
        # Calculate the average of each feature over the last 3 days
        # This becomes our input for prediction
        avg_features = []
        for feature in feature_columns:
            avg_value = last_3_days[feature].mean()
            avg_features.append(avg_value)
        
        # Convert to numpy array for model prediction
        avg_features = np.array([avg_features])
        
        # Use the model to predict the next day's focus score
        predicted_score = model.predict(avg_features)[0]
        
        # Clamp the prediction to 0-100 range (valid focus score range)
        predicted_score = max(0, min(100, predicted_score))
        
        return predicted_score
    
    except Exception as e:
        st.error(f"Error making prediction: {e}")
        return None


def create_prediction_comparison_chart(df, predicted_score):
    """
    Create a chart comparing actual vs predicted focus scores.
    
    This function:
    - Shows actual focus scores from history
    - Adds a predicted score for the next entry
    - Displays both on the same line chart for comparison
    
    Args:
        df: pandas DataFrame with focus data
        predicted_score: Predicted focus score for next day
    
    Returns:
        plotly figure object
    """
    # Create x-axis: entry numbers including the next predicted entry
    entries = list(range(1, len(df) + 2))
    
    # Create y-axis: actual scores + predicted score
    actual_scores = list(df["Normalized Score"]) + [predicted_score]
    
    # Create figure with secondary y-axis if needed
    fig = go.Figure()
    
    # Add line for actual scores
    fig.add_trace(go.Scatter(
        x=entries[:-1],
        y=df["Normalized Score"],
        mode='lines+markers',
        name='Actual Focus Score',
        line=dict(color='#4CAF50', width=3),
        marker=dict(size=8)
    ))
    
    # Add predicted score point
    fig.add_trace(go.Scatter(
        x=[entries[-1]],
        y=[predicted_score],
        mode='markers',
        name='Predicted Next Score',
        marker=dict(color='#FF9800', size=15, symbol='star'),
        line=dict(width=2)
    ))
    
    # Add dashed line connecting actual to predicted
    fig.add_trace(go.Scatter(
        x=[entries[-2], entries[-1]],
        y=[df["Normalized Score"].iloc[-1], predicted_score],
        mode='lines',
        name='Prediction Trend',
        line=dict(color='#FF9800', width=2, dash='dash'),
        showlegend=True
    ))
    
    # Update layout for better appearance
    fig.update_layout(
        title="Actual vs Predicted Focus Score",
        xaxis_title="Entry Number",
        yaxis_title="Focus Score (0-100)",
        hovermode='x unified',
        template='plotly_white',
        height=400,
        yaxis=dict(range=[0, 100]),
        legend=dict(x=0.01, y=0.99)
    )
    
    return fig


def display_ml_prediction(df):
    """
    Display machine learning predictions in a formatted section.
    
    This function:
    - Checks if there's enough data for training
    - Trains the ML model
    - Makes predictions for the next day
    - Displays results and comparison chart
    
    Args:
        df: pandas DataFrame with focus data
    """
    # Check if there's enough data (minimum 5 entries for meaningful ML)
    if len(df) < 5:
        st.info("📊 Not enough data to train ML model. (Need at least 5 entries)")
        return
    
    # Train the ML model
    model, feature_columns = train_ml_model(df)
    
    # Check if model training was successful
    if model is None:
        st.warning("⚠️ Could not train ML model. Please try again later.")
        return
    
    # Make prediction for next day
    predicted_score = predict_next_day_score(df, model, feature_columns)
    
    # Check if prediction was successful
    if predicted_score is None:
        st.warning("⚠️ Could not generate prediction. Please try again later.")
        return
    
    # Display ML Prediction section header
    st.subheader("🧠 ML Prediction & Comparison")
    
    # Display prediction in a nice format
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="🔮 Predicted Next Focus Score",
            value=f"{predicted_score:.2f}",
            delta=None,
            delta_color="normal"
        )
    
    with col2:
        # Show last actual score for comparison
        last_actual = df["Normalized Score"].iloc[-1]
        difference = predicted_score - last_actual
        delta_text = f"{difference:+.2f}" if difference != 0 else "No change"
        st.metric(
            label="📊 Last Actual Score",
            value=f"{last_actual:.2f}",
            delta=delta_text,
            delta_color="normal" if difference >= 0 else "inverse"
        )
    
    with col3:
        # Show accuracy note
        st.metric(
            label="📈 Model Type",
            value="Linear Regression",
            delta=None,
            delta_color="normal"
        )
    
    # Display comparison chart
    comparison_chart = create_prediction_comparison_chart(df, predicted_score)
    st.plotly_chart(comparison_chart, use_container_width=True)
    
    # Display insights about the prediction
    st.info("""
    **How the Prediction Works:**
    - Uses data from your last 3 days (average)
    - Features: Study hours, Coding hours, Sleep hours, Mood, Distraction count
    - Machine Learning Model: Linear Regression
    - Helps you prepare for your next day's focus!
    """)


def calculate_model_performance(df, model, feature_columns):
    """
    Calculate performance metrics for the trained ML model.
    
    This function:
    - Calculates R² Score (0-1, higher is better)
    - Calculates Mean Squared Error (MSE, lower is better)
    
    R² Score: Shows how well the model fits the data (1.0 = perfect)
    MSE: Average of squared differences between actual and predicted values
    
    Args:
        df: pandas DataFrame with focus data
        model: Trained LinearRegression model
        feature_columns: List of feature column names
    
    Returns:
        tuple: (r2_score_value, mse_value) or (None, None) if calculation fails
    """
    try:
        # Extract features and target from the DataFrame
        X = df[feature_columns].values     # Features (input)
        y = df["Normalized Score"].values  # Target (actual focus scores)
        
        # Make predictions using the trained model
        y_pred = model.predict(X)
        
        # Calculate R² Score (coefficient of determination)
        # 1.0 = perfect predictions, 0.0 = model is as good as constant average
        r2 = r2_score(y, y_pred)
        
        # Calculate Mean Squared Error (MSE)
        # Lower MSE means better predictions
        mse = mean_squared_error(y, y_pred)
        
        return r2, mse
    
    except Exception as e:
        st.error(f"Error calculating metrics: {e}")
        return None, None


def create_correlation_heatmap(df):
    """
    Create a correlation heatmap showing relationships between features.
    
    This function:
    - Selects relevant features for analysis
    - Calculates correlation matrix using pandas
    - Creates an interactive visual heatmap using Plotly
    
    Correlation values range from -1 to 1:
    - Close to 1: Strong positive correlation (both increase together)
    - Close to -1: Strong negative correlation (one increases, other decreases)
    - Close to 0: No correlation (independent)
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        plotly figure object or None if creation fails
    """
    try:
        # Select features for correlation analysis
        feature_columns = [
            "Study Hours", 
            "Coding Hours", 
            "Sleep Hours", 
            "Mood", 
            "Distractions",
            "Normalized Score"
        ]
        
        # Create a subset of the DataFrame with only these features
        correlation_data = df[feature_columns]
        
        # Calculate the correlation matrix
        # This shows how each feature correlates with every other feature
        correlation_matrix = correlation_data.corr()
        
        # Create an interactive heatmap using Plotly
        fig = go.Figure(data=go.Heatmap(
            z=correlation_matrix.values,
            x=correlation_matrix.columns,
            y=correlation_matrix.columns,
            colorscale='RdBu',
            zmid=0,
            zmin=-1,
            zmax=1,
            text=np.round(correlation_matrix.values, 2),
            texttemplate='%{text:.2f}',
            textfont={"size": 10},
            colorbar=dict(title="Correlation")
        ))
        
        # Update layout for better appearance
        fig.update_layout(
            title="Feature Correlation Heatmap",
            xaxis_title="Features",
            yaxis_title="Features",
            height=600,
            width=800,
            template='plotly_white'
        )
        
        return fig
    
    except Exception as e:
        st.error(f"Error creating heatmap: {e}")
        return None


def display_feature_importance(model, feature_columns):
    """
    Display feature importance based on model coefficients.
    
    This function:
    - Extracts coefficients from the linear regression model
    - Shows which features have the highest impact on focus score
    - Creates a clean table display
    
    In Linear Regression:
    - Positive coefficient: Feature increases focus score
    - Negative coefficient: Feature decreases focus score
    - Larger absolute value: Stronger impact on focus score
    
    Args:
        model: Trained LinearRegression model
        feature_columns: List of feature column names
    """
    try:
        # Create a DataFrame of feature importance
        # model.coef_ contains the coefficients for each feature
        importance_df = pd.DataFrame({
            'Feature': feature_columns,
            'Coefficient': model.coef_,
            'Impact': ['↑ Increases' if c > 0 else '↓ Decreases' for c in model.coef_]
        })
        
        # Sort by absolute coefficient value (largest impact first)
        importance_df['Abs_Coefficient'] = importance_df['Coefficient'].abs()
        importance_df = importance_df.sort_values('Abs_Coefficient', ascending=False)
        importance_df = importance_df.drop('Abs_Coefficient', axis=1)
        
        # Display the importance table
        st.write("**Feature Importance (Based on Model Coefficients):**")
        st.dataframe(importance_df, use_container_width=True)
        
        # Find and highlight the most important feature
        most_important_feature = importance_df.iloc[0]
        st.success(f"""
        **Most Influential Feature:** {most_important_feature['Feature']}
        - Coefficient: {most_important_feature['Coefficient']:.4f}
        - Impact: {most_important_feature['Impact']}
        """)
    
    except Exception as e:
        st.error(f"Error displaying feature importance: {e}")


def display_advanced_analytics(df):
    """
    Display advanced ML analytics including model performance and correlations.
    
    This function:
    - Checks if there's enough data
    - Calculates model performance metrics
    - Displays correlation heatmap
    - Shows feature importance
    
    Args:
        df: pandas DataFrame with focus data
    """
    # Check if there's enough data (minimum 5 entries)
    if len(df) < 5:
        st.info("📊 Need more data for advanced analytics. (Need at least 5 entries)")
        return
    
    # Train the model
    model, feature_columns = train_ml_model(df)
    
    if model is None:
        st.warning("⚠️ Could not train model for analytics.")
        return
    
    # Display section header
    st.subheader("📊 Advanced ML Analytics")
    
    # Calculate and display model performance metrics
    r2, mse = calculate_model_performance(df, model, feature_columns)
    
    if r2 is not None and mse is not None:
        # Display MODEL PERFORMANCE section
        st.markdown("#### ---- MODEL PERFORMANCE ----")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # R² Score metric
            st.metric(
                label="📈 R² Score (Model Fit)",
                value=f"{r2:.4f}",
                delta=None,
                delta_color="normal",
                help="1.0 = Perfect fit, 0.0 = Poor fit"
            )
        
        with col2:
            # MSE metric
            st.metric(
                label="📉 Mean Squared Error",
                value=f"{mse:.4f}",
                delta=None,
                delta_color="normal",
                help="Lower is better. Average squared prediction error."
            )
        
        # Display explanation of metrics
        st.info(f"""
        **Model Performance Explanation:**
        - **R² Score:** {r2:.4f} - Shows how well the model explains variance in focus scores
        - **MSE:** {mse:.4f} - Average squared difference between actual and predicted values
        
        The model uses Linear Regression to identify patterns in your focus data.
        """)
    
    # Add spacing
    st.markdown("---")
    
    # Display correlation heatmap
    st.markdown("#### Feature Correlation Heatmap")
    st.write("Showing how each feature correlates with others:")
    
    heatmap_fig = create_correlation_heatmap(df)
    if heatmap_fig is not None:
        st.plotly_chart(heatmap_fig, use_container_width=True, key="heatmap_chart")
    
    # Add spacing
    st.markdown("---")
    
    # Display feature importance
    st.markdown("#### Feature Importance Analysis")
    display_feature_importance(model, feature_columns)


def train_random_forest_model(df, feature_columns):
    """
    Train a Random Forest Regressor model for comparison with Linear Regression.
    
    Random Forest is an ensemble learning method that:
    - Uses multiple decision trees
    - Averages their predictions for a final result
    - Often captures non-linear patterns better than Linear Regression
    
    Args:
        df: pandas DataFrame with focus data
        feature_columns: List of feature column names
    
    Returns:
        tuple: (trained model, feature_columns) or (None, None) if training fails
    """
    try:
        # Extract features and target from the DataFrame
        X = df[feature_columns].values  # Features
        y = df["Normalized Score"].values  # Target
        
        # Create Random Forest Regressor
        # n_estimators: Number of trees in the forest
        # random_state: For reproducibility
        model = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)
        
        # Train the model
        model.fit(X, y)
        
        return model, feature_columns
    
    except Exception as e:
        st.error(f"Error training Random Forest model: {e}")
        return None, None


def display_model_comparison(df):
    """
    Compare performance between Linear Regression and Random Forest models.
    
    This function:
    - Trains both models using the same data
    - Calculates R² and MSE for both
    - Displays comparison in a clean format
    - Highlights the better performing model
    
    Args:
        df: pandas DataFrame with focus data
    """
    # Check if there's enough data
    if len(df) < 5:
        st.info("📊 Need more data for model comparison. (Need at least 5 entries)")
        return
    
    # Train both models
    lr_model, feature_columns = train_ml_model(df)
    rf_model, _ = train_random_forest_model(df, feature_columns)
    
    if lr_model is None or rf_model is None:
        st.warning("⚠️ Could not train models for comparison.")
        return
    
    # Display section header
    st.subheader("🏆 Elite Model Comparison")
    
    # Calculate metrics for both models
    X = df[feature_columns].values
    y = df["Normalized Score"].values
    
    # Linear Regression metrics
    y_pred_lr = lr_model.predict(X)
    r2_lr = r2_score(y, y_pred_lr)
    mse_lr = mean_squared_error(y, y_pred_lr)
    
    # Random Forest metrics
    y_pred_rf = rf_model.predict(X)
    r2_rf = r2_score(y, y_pred_rf)
    mse_rf = mean_squared_error(y, y_pred_rf)
    
    # Display comparison header
    st.markdown("#### ---- MODEL COMPARISON ----")
    
    # Create two columns for side-by-side comparison
    col1, col2 = st.columns(2)
    
    # Linear Regression column
    with col1:
        with st.container():
            st.write("**Linear Regression**")
            st.metric("R² Score", f"{r2_lr:.4f}", delta=None)
            st.metric("MSE", f"{mse_lr:.4f}", delta=None)
    
    # Random Forest column
    with col2:
        with st.container():
            st.write("**Random Forest Regressor**")
            st.metric("R² Score", f"{r2_rf:.4f}", delta=None)
            st.metric("MSE", f"{mse_rf:.4f}", delta=None)
    
    # Determine which model is better
    # Higher R² is better, Lower MSE is better
    r2_better = "Linear Regression" if r2_lr > r2_rf else "Random Forest"
    mse_better = "Linear Regression" if mse_lr < mse_rf else "Random Forest"
    
    # Display winner with visual emphasis
    st.markdown("---")
    
    if r2_lr > r2_rf and mse_lr < mse_rf:
        # Linear Regression wins on both metrics
        st.success("🎯 **Linear Regression performs better** on this dataset!")
        st.write(f"- Better R² Score: +{(r2_lr - r2_rf):.4f}")
        st.write(f"- Better MSE: -{(mse_rf - mse_lr):.4f} (lower is better)")
    elif r2_rf > r2_lr and mse_rf < mse_lr:
        # Random Forest wins on both metrics
        st.success("🎯 **Random Forest performs better** on this dataset!")
        st.write(f"- Better R² Score: +{(r2_rf - r2_lr):.4f}")
        st.write(f"- Better MSE: -{(mse_lr - mse_rf):.4f} (lower is better)")
    else:
        # Mixed results
        st.info("📊 **Mixed Results:**")
        st.write(f"- Better R² Score: {r2_better}")
        st.write(f"- Better MSE: {mse_better}")
        st.write("Both models have strengths in different areas.")


def detect_burnout_risk(df):
    """
    Detect burnout risk based on multiple indicators.
    
    Rules for burnout detection:
    1. Recent Focus Score is 20% lower than average
    2. Sleep hours < 5
    3. Distraction count > 8
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        tuple: (is_at_risk, reasons_list) where is_at_risk is boolean
    """
    # Get latest entry
    latest = df.iloc[-1]
    
    # Calculate average focus score
    avg_focus = df["Normalized Score"].mean()
    
    # Storage for risk reasons
    reasons = []
    is_at_risk = False
    
    # Rule 1: Check if latest focus score is 20% lower than average
    # 20% lower = latest < (average * 0.8)
    if latest["Normalized Score"] < (avg_focus * 0.8):
        difference = avg_focus - latest["Normalized Score"]
        reasons.append(f"📉 Focus score dropped {difference:.1f} points (20% below average)")
        is_at_risk = True
    
    # Rule 2: Check if sleep is insufficient (less than 5 hours)
    if latest["Sleep Hours"] < 5:
        reasons.append(f"😴 Sleep deprivation: Only {latest['Sleep Hours']:.1f} hours (recommended: 7-9)")
        is_at_risk = True
    
    # Rule 3: Check if distractions are excessive (more than 8)
    if latest["Distractions"] > 8:
        reasons.append(f"📵 High distraction count: {int(latest['Distractions'])} times (threshold: 8)")
        is_at_risk = True
    
    return is_at_risk, reasons


def calculate_productivity_stability(df):
    """
    Calculate productivity stability using standard deviation of focus scores.
    
    Standard Deviation measures consistency:
    - Low SD (< 10): Very stable, consistent productivity
    - Medium SD (10-20): Moderate stability with some fluctuation
    - High SD (> 20): Highly inconsistent, unstable productivity
    
    Args:
        df: pandas DataFrame with focus data
    
    Returns:
        tuple: (std_dev, stability_level, description)
    """
    # Calculate standard deviation of focus scores
    # std() = how much scores vary from the average
    std_dev = df["Normalized Score"].std()
    
    # Classify stability based on standard deviation
    if std_dev < 10:
        stability = "Very Stable"
        description = "Your productivity is consistent. Great job maintaining steady focus!"
        emoji = "✅"
    elif std_dev < 20:
        stability = "Moderately Stable"
        description = "Your productivity has some fluctuations but generally stable."
        emoji = "⚠️"
    else:
        stability = "Highly Unstable"
        description = "Your productivity varies significantly. Consider optimizing your routine."
        emoji = "❌"
    
    return std_dev, stability, description, emoji


def display_burnout_detection(df):
    """
    Display burnout detection warnings if risk is detected.
    
    Args:
        df: pandas DataFrame with focus data
    """
    # Detect burnout risk
    is_at_risk, reasons = detect_burnout_risk(df)
    
    # Only display if there's risk
    if is_at_risk:
        # Display critical warning box
        st.warning("🚨 **BURNOUT RISK DETECTED!**", icon="⚠️")
        st.error("Please take immediate action to protect your wellbeing!")
        st.write("\n**Reasons for concern:**")
        for reason in reasons:
            st.write(reason)
        
        # Provide recommendations
        st.info("""
        **Recommended Actions:**
        - Take a break from work/study
        - Get more sleep tonight
        - Reduce screen time and distractions
        - Consider a short vacation or rest day
        - Talk to someone about your stress
        """)


def display_stability_metrics(df):
    """
    Display productivity stability analysis.
    
    Args:
        df: pandas DataFrame with focus data
    """
    # Calculate stability metrics
    std_dev, stability, description, emoji = calculate_productivity_stability(df)
    
    # Display section header
    st.subheader("📈 Productivity Stability Index")
    
    # Display stability level with visual emphasis
    st.metric(
        label="Stability Level",
        value=stability,
        delta=None,
        delta_color="normal"
    )
    
    # Display standard deviation metric
    st.metric(
        label="Standard Deviation (Lower = More Stable)",
        value=f"{std_dev:.2f}",
        delta=None,
        delta_color="normal"
    )
    
    # Display description with emoji
    if std_dev < 10:
        st.success(f"{emoji} {description}")
    elif std_dev < 20:
        st.warning(f"{emoji} {description}")
    else:
        st.error(f"{emoji} {description}")
    
    # Display detailed explanation
    st.info("""
    **Understanding Stability:**
    - **Standard Deviation:** Measures how much your focus scores vary
    - **Low (< 10):** Very consistent productivity
    - **Medium (10-20):** Some fluctuation, but generally stable
    - **High (> 20):** Significant ups and downs in productivity
    
    **Tips:**
    - Track patterns to identify what causes fluctuations
    - Build routines to stabilize your productivity
    - Adjust one variable at a time to see its impact
    """)


def main():
    """
    Main function that runs the entire Streamlit dashboard.
    """
    # Display page title
    st.title("🎯 FocusDNA – AI Productivity Dashboard")
    
    # Add a brief description
    st.write("""
    Track your focus, analyze your habits, and get AI-powered insights
    to improve your productivity.
    """)
    
    # Load data from CSV
    df = load_data()
    
    # Check if data is available
    if df is None or len(df) == 0:
        st.warning("⚠️ No data yet. Please run the CLI version first to collect some data.")
        st.markdown("""
        ### Getting Started:
        1. Run the CLI version: `python focus_tracker.py`
        2. Enter your daily focus data
        3. Come back to this dashboard to see your insights!
        """)
        return
    
    # Display metric cards
    st.subheader("📈 Your Performance Metrics")
    metrics = calculate_metrics(df)
    display_metric_cards(metrics)
    
    # Add spacing
    st.markdown("---")
    
    # Display charts in two columns
    col1, col2 = st.columns(2)
    
    # Column 1: Focus Score Progress
    with col1:
        focus_chart = create_focus_score_chart(df)
        st.plotly_chart(focus_chart, use_container_width=True, key="focus_chart")
    
    # Column 2: Daily Habits
    with col2:
        habits_chart = create_habits_chart(df)
        st.plotly_chart(habits_chart, use_container_width=True, key="habits_chart")
    
    # Add spacing
    st.markdown("---")
    
    # Display AI Analysis section
    display_ai_analysis(df)
    
    # Add spacing
    st.markdown("---")
    
    # Display ML Prediction section
    display_ml_prediction(df)
    
    # Add spacing
    st.markdown("---")
    
    # Display Advanced Analytics section
    display_advanced_analytics(df)
    
    # Add spacing
    st.markdown("---")
    
    # ELITE MODE FEATURES
    # Display Model Comparison (Elite Feature #1)
    display_model_comparison(df)
    
    # Add spacing
    st.markdown("---")
    
    # Display Burnout Detection (Elite Feature #2)
    display_burnout_detection(df)
    
    # Add spacing
    st.markdown("---")
    
    # Display Productivity Stability (Elite Feature #3)
    display_stability_metrics(df)
    
    # Add spacing and additional info
    st.markdown("---")
    
    # Display raw data in expandable section
    with st.expander("📋 View Raw Data"):
        st.dataframe(df, use_container_width=True)
    
    # Footer with instructions
    st.markdown("""
    ---
    ### Tips for Best Results:
    - Log your focus data daily for more accurate insights
    - The dashboard updates automatically when new data is added
    - Run the CLI version regularly to keep your data current
    """)


if __name__ == "__main__":
    main()

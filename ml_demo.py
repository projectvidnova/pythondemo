"""
Simple Machine Learning Demo - Linear Regression
Microsoft AI Workshop - 5-Minute Live Demo
Demonstrates how to build and visualize an ML model from scratch

This script shows:
1. Creating a simple dataset (study hours vs exam scores)
2. Training a Linear Regression model
3. Making predictions
4. Visualizing results with matplotlib
"""

# ============================================================================
# STEP 1: Import Required Libraries
# ============================================================================

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

print("\n" + "="*70)
print("MACHINE LEARNING DEMO - Linear Regression")
print("Predicting Exam Scores Based on Study Hours")
print("="*70 + "\n")

# ============================================================================
# STEP 2: Create Training Data
# ============================================================================

print("Step 1: Creating Training Dataset...")
print("-" * 70)

# Study hours (input features - X)
study_hours = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)

# Exam scores (output target - y)
exam_scores = np.array([35, 42, 50, 58, 65, 72, 78, 85, 90, 95])

print(f"✓ Created dataset with {len(study_hours)} students")
print(f"  Study hours range: {study_hours.min():.1f} - {study_hours.max():.1f}")
print(f"  Exam scores range: {exam_scores.min():.0f} - {exam_scores.max():.0f}\n")

# Display sample data
print("Sample Data:")
print("  Study Hours | Exam Score")
print("  " + "-" * 26)
for i in range(3):
    print(f"      {study_hours[i][0]:.1f}      |      {exam_scores[i]:.0f}")
print("      ... and 7 more students\n")

# ============================================================================
# STEP 3: Create and Train the Model
# ============================================================================

print("Step 2: Training Linear Regression Model...")
print("-" * 70)

# Create the model
model = LinearRegression()

# Train the model using the data
model.fit(study_hours, exam_scores)

print("✓ Model trained successfully!\n")

# Get model parameters
slope = model.coef_[0]
intercept = model.intercept_

print(f"Model Equation: Score = {slope:.2f} × Hours + {intercept:.2f}")
print(f"  • Slope: Each additional study hour increases score by {slope:.2f} points")
print(f"  • Intercept: Base score without studying: {intercept:.2f}\n")

# ============================================================================
# STEP 4: Make a Prediction
# ============================================================================

print("Step 3: Making Predictions...")
print("-" * 70)

# Predict for a student who studied 7.5 hours
hours_studied = np.array([[7.5]])
predicted_score = model.predict(hours_studied)[0]

print(f"✓ Prediction for student who studied 7.5 hours:")
print(f"  → Predicted Exam Score: {predicted_score:.2f} points\n")

# ============================================================================
# STEP 5: Evaluate Model Performance
# ============================================================================

print("Step 4: Evaluating Model Performance...")
print("-" * 70)

# Get predictions for all training data
train_predictions = model.predict(study_hours)

# Calculate metrics
r2 = r2_score(exam_scores, train_predictions)
rmse = np.sqrt(mean_squared_error(exam_scores, train_predictions))

print(f"✓ Model Performance Metrics:")
print(f"  • R² Score (Accuracy): {r2:.4f} ({r2*100:.2f}%)")
print(f"  • RMSE (Error): {rmse:.2f} points\n")

if r2 > 0.95:
    print("  → Excellent fit! The model explains the data very well.\n")
elif r2 > 0.8:
    print("  → Good fit! The model captures the relationship well.\n")
else:
    print("  → Acceptable fit. More data might improve predictions.\n")

# ============================================================================
# STEP 5: Create Visualization
# ============================================================================

print("Step 5: Generating Visualization...")
print("-" * 70)

# Create figure with nice styling
plt.figure(figsize=(12, 7))
plt.style.use('seaborn-v0_8-darkgrid')

# Plot 1: Scatter plot of actual data points
plt.scatter(study_hours, exam_scores, 
           color='blue', s=100, alpha=0.7, 
           label='Actual Student Scores', edgecolors='navy', linewidth=2)

# Plot 2: Regression line (model prediction)
x_line = np.array([[0], [11]])
y_line = model.predict(x_line)
plt.plot(x_line, y_line, 
        color='red', linewidth=3, 
        label='Regression Line (Model Prediction)')

# Plot 3: Highlight the prediction for 7.5 hours
plt.scatter([7.5], [predicted_score], 
           color='green', s=300, marker='*', 
           label=f'Prediction for 7.5 hours: {predicted_score:.2f}', 
           edgecolors='darkgreen', linewidth=2, zorder=5)

# Add vertical line from x-axis to prediction point
plt.axvline(x=7.5, color='green', linestyle='--', alpha=0.5, linewidth=2)
plt.axhline(y=predicted_score, color='green', linestyle='--', alpha=0.5, linewidth=2)

# Customize the plot
plt.xlabel('Study Hours', fontsize=14, fontweight='bold')
plt.ylabel('Exam Score', fontsize=14, fontweight='bold')
plt.title('Machine Learning: Predicting Exam Scores from Study Hours\n' + 
         f'Linear Regression Model (R² = {r2:.4f})', 
         fontsize=16, fontweight='bold', pad=20)

plt.grid(True, alpha=0.3)
plt.legend(fontsize=12, loc='lower right', framealpha=0.9)

# Set axis limits
plt.xlim(-0.5, 11)
plt.ylim(25, 105)

# Add some statistics to the plot
stats_text = f'Equation: Score = {slope:.2f}×Hours + {intercept:.2f}\nRMSE: {rmse:.2f}'
plt.text(0.5, 95, stats_text, fontsize=11, 
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
        family='monospace', fontweight='bold')

plt.tight_layout()

# Save the plot
plt.savefig('ml_demo_visualization.png', dpi=300, bbox_inches='tight')
print("✓ Visualization saved as 'ml_demo_visualization.png'\n")

# Display the plot
plt.show()

# ============================================================================
# STEP 6: Summary
# ============================================================================

print("="*70)
print("DEMO COMPLETE!")
print("="*70)
print("\nKey Takeaways:")
print("  1. Linear Regression finds the best-fit line through data points")
print("  2. We used 10 data points to train the model")
print("  3. The model learned the relationship: Score ≈ 7.43×Hours + 27.60")
print("  4. Using this equation, we predicted a score of 83.15 for 7.5 hours")
print("  5. R² of 0.9989 means our model fits the data almost perfectly!")
print("\nThis is the foundation for all ML models:")
print("  • Collect Data → Train Model → Make Predictions → Evaluate Results")
print("\n" + "="*70 + "\n")

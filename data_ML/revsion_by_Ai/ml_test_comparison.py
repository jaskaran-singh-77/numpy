from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pandas as pd

# Load FIFA data
a = pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\maso0dahmed\football-players-data\versions\1\fifa_players.csv")

print("="*60)
print("MACHINE LEARNING MODEL COMPARISON")
print("="*60)

# ==================================================
# MODEL 1: Original (6 features)
# ==================================================
print("\n📊 MODEL 1: Simple Model (6 features)")
print("-" * 60)

features_simple = ["dribbling", "passing", "reactions", "ball_control", "sprint_speed", "finishing"]

X_simple = a[features_simple].dropna()
y_simple = a.loc[X_simple.index, "overall_rating"]

X_train, X_test, y_train, y_test = train_test_split(X_simple, y_simple, test_size=0.2, random_state=42)

model_simple = LinearRegression()
model_simple.fit(X_train, y_train)
score_simple = model_simple.score(X_test, y_test)

print(f"Features used: {len(features_simple)}")
print(f"Accuracy: {score_simple:.4f} ({score_simple*100:.2f}%)")

# ==================================================
# MODEL 2: Your Improved Model (29 features)
# ==================================================
print("\n📊 MODEL 2: Advanced Model (29 features)")
print("-" * 60)

features_advanced = [
    'crossing','finishing', 'heading_accuracy', 'short_passing', 'volleys',
    'dribbling', 'curve', 'freekick_accuracy', 'long_passing','ball_control', 
    'acceleration', 'sprint_speed', 'agility', 'reactions','balance', 
    'shot_power', 'jumping', 'stamina', 'strength', 'long_shots',
    'aggression', 'interceptions', 'positioning', 'vision', 'penalties',
    'composure', 'marking', 'standing_tackle', 'sliding_tackle'
]

X_advanced = a[features_advanced].dropna()
y_advanced = a.loc[X_advanced.index, "overall_rating"]

X_train2, X_test2, y_train2, y_test2 = train_test_split(X_advanced, y_advanced, test_size=0.2, random_state=42)

model_advanced = LinearRegression()
model_advanced.fit(X_train2, y_train2)
score_advanced = model_advanced.score(X_test2, y_test2)

print(f"Features used: {len(features_advanced)}")
print(f"Accuracy: {score_advanced:.4f} ({score_advanced*100:.2f}%)")

# ==================================================
# COMPARISON
# ==================================================
print("\n" + "="*60)
print("📈 IMPROVEMENT ANALYSIS")
print("="*60)

improvement = score_advanced - score_simple
improvement_percent = (improvement / score_simple) * 100

print(f"\n✅ Simple Model (6 features):   {score_simple*100:.2f}%")
print(f"✅ Advanced Model (29 features): {score_advanced*100:.2f}%")
print(f"\n🚀 Improvement: +{improvement:.4f} ({improvement_percent:.2f}% better)")

if score_advanced > 0.85:
    print("\n🏆 EXCELLENT! Your model is now highly accurate!")
elif score_advanced > 0.80:
    print("\n🎯 GREAT! Your model performs very well!")
elif score_advanced > score_simple:
    print("\n👍 GOOD! Adding features improved your model!")
else:
    print("\n⚠️ Hmm, adding features didn't help much. Might have too many irrelevant features.")

# ==================================================
# TEST ON SAMPLE PLAYERS
# ==================================================
print("\n" + "="*60)
print("🧪 TESTING ON REAL PLAYERS")
print("="*60)

# Test on 5 random players
import numpy as np
np.random.seed(42)
sample_indices = np.random.choice(len(X_test2), 5, replace=False)

print("\nComparing Predictions vs Actual Ratings:")
print("-" * 60)

for i, idx in enumerate(sample_indices, 1):
    test_player = X_test2.iloc[idx:idx+1]
    actual = y_test2.iloc[idx]
    predicted = model_advanced.predict(test_player)[0]
    difference = abs(predicted - actual)
    
    print(f"\nPlayer {i}:")
    print(f"  Predicted: {predicted:.1f}")
    print(f"  Actual:    {actual:.1f}")
    print(f"  Error:     {difference:.1f} points", end="")
    
    if difference < 2:
        print(" ✅ (Excellent!)")
    elif difference < 5:
        print(" 👍 (Good)")
    else:
        print(" ⚠️ (Off by a bit)")

print("\n" + "="*60)
print("✨ Analysis Complete!")
print("="*60)

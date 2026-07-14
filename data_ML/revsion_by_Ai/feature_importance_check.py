import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# Load data
a = pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\maso0dahmed\football-players-data\versions\1\fifa_players.csv")

# Your 29 features
features = [
    'crossing','finishing', 'heading_accuracy', 'short_passing', 'volleys',
    'dribbling', 'curve', 'freekick_accuracy', 'long_passing','ball_control', 
    'acceleration', 'sprint_speed', 'agility', 'reactions','balance', 
    'shot_power', 'jumping', 'stamina', 'strength', 'long_shots',
    'aggression', 'interceptions', 'positioning', 'vision', 'penalties',
    'composure', 'marking', 'standing_tackle', 'sliding_tackle'
]

# Prepare data
X = a[features].dropna()
y = a.loc[X.index, "overall_rating"]

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

print("="*70)
print("🔍 WHICH FEATURES ACTUALLY MATTER?")
print("="*70)

# Get feature importance (coefficients)
importance = pd.DataFrame({
    'Feature': features,
    'Importance': abs(model.coef_)  # Absolute value of coefficient
}).sort_values('Importance', ascending=False)

print("\n📊 TOP 10 MOST IMPORTANT FEATURES:")
print("-"*70)
for i, row in importance.head(10).iterrows():
    print(f"{row['Feature']:20s} → Impact: {row['Importance']:.3f}")

print("\n📊 TOP 10 LEAST IMPORTANT FEATURES:")
print("-"*70)
for i, row in importance.tail(10).iterrows():
    print(f"{row['Feature']:20s} → Impact: {row['Importance']:.3f}")

# Visualize
plt.figure(figsize=(12, 8))
plt.barh(importance['Feature'], importance['Importance'])
plt.xlabel('Importance (Coefficient Size)')
plt.title('Feature Importance: Which Stats Matter Most for Overall Rating?')
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=150, bbox_inches='tight')
print("\n📊 Chart saved as 'feature_importance.png'")

# Try with only TOP 10 features
print("\n" + "="*70)
print("🧪 TESTING: What if we only use the TOP 10 most important features?")
print("="*70)

top_10_features = importance.head(10)['Feature'].tolist()

X_top = a[top_10_features].dropna()
y_top = a.loc[X_top.index, "overall_rating"]

X_train_top, X_test_top, y_train_top, y_test_top = train_test_split(X_top, y_top, test_size=0.2, random_state=42)

model_top = LinearRegression()
model_top.fit(X_train_top, y_train_top)
score_top = model_top.score(X_test_top, y_test_top)

score_all = model.score(X_test, y_test)

print(f"\n✅ Model with ALL 29 features:  {score_all*100:.2f}%")
print(f"✅ Model with TOP 10 features:  {score_top*100:.2f}%")

if score_top > score_all:
    print(f"\n🎯 WOW! Using FEWER features actually IMPROVED accuracy!")
    print(f"   Improvement: +{(score_top - score_all)*100:.2f}%")
elif score_top > score_all - 0.01:
    print(f"\n💡 Using FEWER features gives similar accuracy with less data needed!")
else:
    print(f"\n📉 Using fewer features decreased accuracy by {(score_all - score_top)*100:.2f}%")

print("\n" + "="*70)
print("💡 KEY INSIGHT: More features ≠ Better predictions!")
print("   Sometimes focusing on the RIGHT features is better than using ALL features.")
print("="*70)

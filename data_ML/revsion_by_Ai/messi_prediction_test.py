import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Load data
a = pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\maso0dahmed\football-players-data\versions\1\fifa_players.csv")

print("="*70)
print("⚽ MESSI RATING PREDICTION TEST")
print("="*70)

# Features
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

# Find Messi's index BEFORE splitting
messi_index = a[a["name"] == "L. Messi"].index[0]
print(f"\nMessi's index in original data: {messi_index}")

# Split (with random_state for reproducibility)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Check data types
print(f"\nData types after split:")
print(f"X_train type: {type(X_train)}")
print(f"y_train type: {type(y_train)}")

# Train model
model = LinearRegression()
model.fit(X_train, y_train)
accuracy = model.score(X_test, y_test)
print(f"\n✅ Model trained!")
print(f"Accuracy: {accuracy*100:.2f}%")

# Check if Messi is in test or train set
if messi_index in X_train.index:
    print(f"\n📚 Messi is in TRAINING set")
    print("   (Model learned from his stats)")
    in_test = False
elif messi_index in X_test.index:
    print(f"\n🔍 Messi is in TEST set")
    print("   (Model has never seen him!)")
    in_test = True
else:
    print(f"\n⚠️ Messi not found in either set (missing data?)")
    in_test = None

# Predict Messi's rating
print("\n" + "="*70)
print("⚽ MESSI'S RATING PREDICTION")
print("="*70)

if messi_index in X.index:
    messi_stats = X.loc[[messi_index]]  # Keep as DataFrame
    messi_real_rating = y.loc[messi_index]
    messi_predicted = model.predict(messi_stats)[0]
    
    print(f"\nPredicted rating: {messi_predicted:.2f}")
    print(f"Actual rating:    {messi_real_rating}")
    print(f"Difference:       {abs(messi_predicted - messi_real_rating):.2f} points")
    
    if abs(messi_predicted - messi_real_rating) < 2:
        print("\n🎯 Excellent prediction! Very close!")
    elif abs(messi_predicted - messi_real_rating) < 5:
        print("\n👍 Good prediction! Pretty close.")
    else:
        print("\n⚠️ Prediction is off by a bit.")
    
    # Show Messi's top stats
    print(f"\nMessi's Top 5 Stats:")
    messi_stats_series = messi_stats.iloc[0].sort_values(ascending=False).head(5)
    for stat, value in messi_stats_series.items():
        print(f"  {stat:20s}: {value:.0f}")
else:
    print("⚠️ Messi has missing data in required features")

print("\n" + "="*70)

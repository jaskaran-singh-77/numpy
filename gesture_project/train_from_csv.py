import pandas as pd
import pickle
import ast
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

print("Loading gesture_data_clean.csv...")
df = pd.read_csv('gesture_data_clean.csv')
df = df.dropna()
print(f"Total rows: {len(df)}")
print(f"Labels: {sorted(df['label'].unique())}")
print(df['label'].value_counts().to_dict())

# Convert string back to list
X = df['data'].apply(lambda x: pd.Series(ast.literal_eval(x)))
y = df['label']

print(f"\nFeatures shape: {X.shape}")

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train
print("Training Random Forest...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print(f"Train accuracy: {model.score(X_train, y_train):.2%}")
print(f"Test accuracy:  {model.score(X_test, y_test):.2%}")

# Save
pickle.dump(model, open('gesture_model_full.pkl', 'wb'))
print("\n✓ Model saved!")

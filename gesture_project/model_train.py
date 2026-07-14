#%%
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pandas as pd
import ast
import pickle
import os

CSV_PATH = 'gesture_project/isl_landmarks.csv'
MODEL_PATH = 'gesture_project/model.pkl'

# Fail immediately if the CSV is missing — no silent stale-file training
assert os.path.exists(CSV_PATH), (
    f"ERROR: {CSV_PATH} not found. Run data_extract.py first."
)

print(f"Loading {CSV_PATH}...")
df = pd.read_csv(CSV_PATH)
print(f"Loaded {len(df)} samples | Labels: {sorted(df['label'].unique())}")

X = df["data"].apply(lambda x: pd.Series(ast.literal_eval(x)))
Y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
print(f"Train: {len(X_train)} | Test: {len(X_test)}")

print("Training RandomForest...")
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

train_acc = model.score(X_train, y_train)
test_acc  = model.score(X_test,  y_test)
print(f"Train accuracy: {train_acc*100:.2f}%")
print(f"Test  accuracy: {test_acc*100:.2f}%")

pickle.dump(model, open(MODEL_PATH, 'wb'))
print(f"Model saved to {MODEL_PATH}")

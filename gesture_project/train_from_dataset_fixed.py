"""
Fixed version: Train on ALL gesture images (A-Z)
"""
#%%
import os
import cv2
import mediapipe as mp
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle

# Setup MediaPipe
mp_hand = mp.solutions.hands
hands = mp_hand.Hands(static_image_mode=True)

# Get correct path
script_dir = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(script_dir, "..", "Dataset", "Training")

letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

print(f"Dataset path: {dataset_path}")
print(f"Processing all 26 letters...")
print("="*50)

all_data = []
total_count = 0

# Loop through EACH letter
for letter_idx, letter in enumerate(letters):
    letter_path = os.path.join(dataset_path, letter)
    
    print(f"\n[{letter_idx+1}/26] Processing letter: {letter}")
    
    if not os.path.exists(letter_path):
        print(f"  ❌ Path not found: {letter_path}")
        continue
    
    # Get all JPG images
    image_files = [f for f in os.listdir(letter_path) if f.endswith('.jpg')]
    print(f"  Found {len(image_files)} images")
    
    letter_count = 0
    
    # Process EACH image for this letter (only first 100)
    for img_idx, image_file in enumerate(image_files[:100]):
        image_path = os.path.join(letter_path, image_file)
        
        try:
            # Load image
            image = cv2.imread(image_path)
            
            if image is None:
                continue
            
            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Process with MediaPipe
            result = hands.process(rgb_image)
            
            # If hand(s) detected
            if result.multi_hand_landmarks:
                num_hands = len(result.multi_hand_landmarks)
                data_row = []

                if num_hands == 2:
                    # Two hands - extract both (126 values)
                    for hand in result.multi_hand_landmarks:
                        wrist_x = hand.landmark[0].x
                        wrist_y = hand.landmark[0].y
                        wrist_z = hand.landmark[0].z
                        for point in hand.landmark:
                            data_row.extend([
                                point.x - wrist_x,
                                point.y - wrist_y,
                                point.z - wrist_z
                            ])

                elif num_hands == 1:
                    # One hand - extract + pad with zeros (126 values total)
                    hand = result.multi_hand_landmarks[0]
                    wrist_x = hand.landmark[0].x
                    wrist_y = hand.landmark[0].y
                    wrist_z = hand.landmark[0].z
                    for point in hand.landmark:
                        data_row.extend([
                            point.x - wrist_x,
                            point.y - wrist_y,
                            point.z - wrist_z
                        ])
                    data_row.extend([0] * 63)  # pad missing hand with zeros

                # Store data
                all_data.append([data_row, letter])
                letter_count += 1
                total_count += 1
        
        except Exception as e:
            continue
        
        # Print progress every 100 images
        if (img_idx + 1) % 100 == 0:
            print(f"    Processed {img_idx + 1}/{len(image_files)} images...")
    
    print(f"  ✓ Successfully extracted {letter_count} landmarks for {letter}")

print("\n" + "="*50)
print(f"Total samples collected: {total_count}")
print("="*50)

if total_count == 0:
    print("❌ No samples collected! Something went wrong.")
    exit()

# Convert to DataFrame
df = pd.DataFrame(all_data)
print(f"\nDataFrame shape: {df.shape}")

# Prepare data
X = df[0].apply(lambda x: pd.Series(x))
y = df[1]

print(f"Features (X) shape: {X.shape}")
print(f"Labels (y) shape: {y.shape}")
print(f"Unique letters: {y.unique()}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining samples: {len(X_train)}")
print(f"Testing samples: {len(X_test)}")

# Train model
print("\nTraining Random Forest...")
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# Evaluate
train_acc = model.score(X_train, y_train)
test_acc = model.score(X_test, y_test)

print(f"\nTraining accuracy: {train_acc:.2%}")
print(f"Testing accuracy: {test_acc:.2%}")

# Save model
pickle.dump(model, open('gesture_model_full.pkl', 'wb'))
label_map = {letter: i+1 for i, letter in enumerate(sorted(y.unique()))}
pickle.dump(label_map, open('label_map_full.pkl', 'wb'))

print("\n✓ Model saved!")
print("✓ You can now use predict_live.py with this model")

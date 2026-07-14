#%%
import pandas as pd
import numpy as np
import cv2
import mediapipe as mp
import os

# Make sure output folder exists
os.makedirs('gesture_project', exist_ok=True)

# MediaPipe setup - static_image_mode=True for images
model_hand = mp.solutions.hands
hands = model_hand.Hands(static_image_mode=True, max_num_hands=2)


def extract_hand(points):
    """Wrist-center a single hand's 21 landmarks. Returns list of 63 values."""
    wristx = points[0].x
    wristy = points[0].y
    wristz = points[0].z
    row = []
    for point in points:
        row.extend([point.x - wristx, point.y - wristy, point.z - wristz])
    return row


def normalize(landmarks_relative):
    """
    Scale so bounding box of x/y coords spans [-1, 1].
    Removes hand-size variation (distance from camera) while preserving shape.
    Applied after wrist-centering, before saving.
    """
    xs = landmarks_relative[0::3]
    ys = landmarks_relative[1::3]
    scale = max(max(xs) - min(xs), max(ys) - min(ys))
    if scale == 0:
        return landmarks_relative
    return [v / scale for v in landmarks_relative]


# Load dataset from HuggingFace
print("Loading dataset...")
df = pd.read_parquet("hf://datasets/Hemg/Indian_sign_language_dataset/data/train-00000-of-00001-a1731e778755d263.parquet")
print(f"Dataset loaded: {len(df)} images")

# Extract landmarks
all_data = []

for i in range(len(df)):
    try:
        # Convert bytes to image
        l = np.frombuffer(df['image'][i]["bytes"], dtype=np.uint8)
        g = cv2.imdecode(l, cv2.IMREAD_COLOR)
        rgb = cv2.cvtColor(g, cv2.COLOR_BGR2RGB)

        # Process with MediaPipe
        result = hands.process(rgb)

        if result.multi_hand_landmarks:

            if len(result.multi_hand_landmarks) == 2:
                # Sort: Left hand first, Right hand second
                hands_data = list(zip(result.multi_hand_landmarks, result.multi_handedness))
                hands_data.sort(key=lambda x: x[1].classification[0].label)  # 'Left' < 'Right'

                data_row = []
                for hand, _ in hands_data:
                    data_row.extend(extract_hand(hand.landmark))

                # Normalize the full 126-value row together
                data_row = normalize(data_row)
                all_data.append([data_row, df["label"][i]])

            elif len(result.multi_hand_landmarks) == 1:
                hand = result.multi_hand_landmarks[0]
                handedness = result.multi_handedness[0].classification[0].label

                hand_data = extract_hand(hand.landmark)

                if handedness == 'Left':
                    # Left hand in first 63 slots, zeros for missing right
                    data_row = hand_data + [0] * 63
                else:
                    # Right hand in last 63 slots, zeros for missing left
                    data_row = [0] * 63 + hand_data

                # Normalize the full 126-value row together
                data_row = normalize(data_row)
                all_data.append([data_row, df["label"][i]])

    except Exception as e:
        # Skip bad images silently
        continue

    # Progress every 500 images
    if (i + 1) % 500 == 0:
        print(f"Processed {i+1}/{len(df)} | Collected: {len(all_data)} samples")

# Save to CSV — single path, no duplicates
print(f"\nTotal samples collected: {len(all_data)}")
df_out = pd.DataFrame(all_data, columns=['data', 'label'])
df_out.to_csv('gesture_project/isl_landmarks.csv', index=False)
print(f"Done! Saved {len(df_out)} samples to gesture_project/isl_landmarks.csv")

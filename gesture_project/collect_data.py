import mediapipe as mp
import cv2
import pandas as pd
import pickle
import time
import os
import ast
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# ============================================
# MediaPipe Setup
# ============================================
mp_hand = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hand.Hands(static_image_mode=False, max_num_hands=2)

# ============================================
# Camera Setup
# ============================================
cam = cv2.VideoCapture(0)

# ============================================
# Collection Variables
# ============================================
all_data = []
current_letter = None
collecting = False
samples_needed = 50
sample_count = 0
countdown_start = 0

print("="*50)
print("DATA COLLECTION TOOL")
print("="*50)
print("Press A-Z to start collecting that gesture")
print("You have 3 seconds to position your hands")
print("Then hold the gesture until collection is done")
print("Press ESC to quit and save data")
print("="*50)


def extract_hand(landmarks):
    """Wrist-center a single hand's 21 landmarks. Returns list of 63 values."""
    wx, wy, wz = landmarks[0].x, landmarks[0].y, landmarks[0].z
    row = []
    for point in landmarks:
        row.extend([point.x - wx, point.y - wy, point.z - wz])
    return row


# ============================================
# Main Loop
# ============================================
while True:
    ret, frame = cam.read()
    if not ret:
        print("Camera error!")
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hand.HAND_CONNECTIONS)

    # Countdown logic
    if current_letter is not None and not collecting:
        elapsed = time.time() - countdown_start
        remaining = 3 - int(elapsed)
        if remaining > 0:
            cv2.putText(frame, f"Get ready for '{current_letter}': {remaining}",
                       (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 255), 3)
        else:
            collecting = True
            print(f"Collecting '{current_letter}'...")

    # Collection logic
    if collecting and current_letter is not None:
        if result.multi_hand_landmarks:
            num_hands = len(result.multi_hand_landmarks)
            data_row = []

            if num_hands == 2:
                # FIX: sort Left-then-Right so two-handed signs are always
                # stored in the same consistent order
                hands_data = list(zip(result.multi_hand_landmarks, result.multi_handedness))
                hands_data.sort(key=lambda x: x[1].classification[0].label)
                for hand, _ in hands_data:
                    data_row.extend(extract_hand(hand.landmark))

            elif num_hands == 1:
                # FIX: pad according to which hand it actually is, so a lone
                # Left hand and a lone Right hand don't collide in the same slots
                hand = result.multi_hand_landmarks[0]
                handedness = result.multi_handedness[0].classification[0].label
                hand_data = extract_hand(hand.landmark)
                if handedness == 'Left':
                    data_row = hand_data + [0] * 63
                else:
                    data_row = [0] * 63 + hand_data

            all_data.append([data_row, current_letter])
            sample_count += 1

            cv2.putText(frame, f"Collecting '{current_letter}': {sample_count}/{samples_needed}",
                       (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

            if sample_count >= samples_needed:
                print(f"Done! Collected {sample_count} samples for '{current_letter}'")
                print(f"  Total samples so far: {len(all_data)}")
                collecting = False
                current_letter = None
                sample_count = 0
        else:
            cv2.putText(frame, "Show your hand(s)!", (30, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

    cv2.putText(frame, f"Total: {len(all_data)}", (10, frame.shape[0] - 10),
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("Data Collection", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC
        break
    if 65 <= key <= 90 or 97 <= key <= 122:
        new_letter = chr(key).upper()
        print(f"\nKey pressed: {new_letter}")
        current_letter = new_letter
        collecting = False
        sample_count = 0
        countdown_start = time.time()

cam.release()
cv2.destroyAllWindows()

# ============================================
# Save and Train
# ============================================
if len(all_data) == 0:
    print("No data collected!")
else:
    print(f"\nTotal samples collected: {len(all_data)}")

    rows = [{'data': str(item[0]), 'label': item[1]} for item in all_data]
    df_new = pd.DataFrame(rows)

    csv_path = 'gesture_project/gesture_data_clean.csv'
    os.makedirs('gesture_project', exist_ok=True)

    if os.path.exists(csv_path):
        df_existing = pd.read_csv(csv_path)
        # NEW: replace old samples for any letter you're re-collecting,
        # instead of just piling duplicates on top of broken old data
        relabeled = df_new['label'].unique()
        df_existing = df_existing[~df_existing['label'].isin(relabeled)]
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        print(f"Updated. Total now: {len(df_combined)} samples")
    else:
        df_combined = df_new
        print(f"Created new file with {len(df_combined)} samples")

    df_combined.to_csv(csv_path, index=False)
    print(f"Data saved to {csv_path}")

    X = df_combined['data'].apply(lambda x: pd.Series(ast.literal_eval(x)))
    y = df_combined['label']

    print(f"Features shape: {X.shape}")
    print(f"Labels: {sorted(y.unique())}")

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("\nTraining model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)

    print(f"Train accuracy: {model.score(X_train, y_train):.2%}")
    print(f"Test accuracy:  {model.score(X_test, y_test):.2%}")

    model_path = 'gesture_project/gesture_model_full.pkl'
    pickle.dump(model, open(model_path, 'wb'))
    print(f"\nModel saved to {model_path}")
    print("Run predict_live.py to test it!")
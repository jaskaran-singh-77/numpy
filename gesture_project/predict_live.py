#%%
import cv2
import pickle
import pandas as pd
from mediapipe.python.solutions import hands as mp_hand
from mediapipe.python.solutions import drawing_utils as mp_draw

model = pickle.load(open(r'C:/Users/Jaspreet Singh/Desktop/numpy/gesture_project/gesture_model_full.pkl', 'rb'))

hands = mp_hand.Hands(static_image_mode=False, max_num_hands=2)


def extract_hand(landmarks):
    """Wrist-center a single hand's 21 landmarks. Returns list of 63 values."""
    wx, wy, wz = landmarks[0].x, landmarks[0].y, landmarks[0].z
    row = []
    for point in landmarks:
        row.extend([point.x - wx, point.y - wy, point.z - wz])
    return row


cam = cv2.VideoCapture(0)
print("Webcam opened")
print("Press a letter key (A-Z) to label what gesture you're showing")
print("Press 'q' to quit")

expected_letter = None
log = []

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # Mirror - MUST match collect_data.py exactly
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    prediction_text = "No hand"
    data_row = []

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hand.HAND_CONNECTIONS)

        num_hands = len(result.multi_hand_landmarks)

        if num_hands == 2:
            # MATCHES new collect_data.py - sort Left-then-Right for consistent order
            hands_data = list(zip(result.multi_hand_landmarks, result.multi_handedness))
            hands_data.sort(key=lambda x: x[1].classification[0].label)
            for hand, _ in hands_data:
                data_row.extend(extract_hand(hand.landmark))

        elif num_hands == 1:
            # MATCHES new collect_data.py - pad based on which hand it actually is
            hand = result.multi_hand_landmarks[0]
            handedness = result.multi_handedness[0].classification[0].label
            hand_data = extract_hand(hand.landmark)
            if handedness == 'Left':
                data_row = hand_data + [0] * 63
            else:
                data_row = [0] * 63 + hand_data

        if len(data_row) == 126:
            prediction = model.predict([data_row])[0]
            proba = model.predict_proba([data_row])[0]
            confidence = max(proba) * 100
            prediction_text = f"{prediction} ({confidence:.1f}%)"

            correct = None
            if expected_letter is not None:
                correct = (prediction == expected_letter)

            print(f"Predicted: {prediction} | Confidence: {confidence:.1f}% | "
                  f"Expected: {expected_letter} | Correct: {correct}")

            log.append({
                "predicted": prediction,
                "confidence": confidence,
                "expected": expected_letter,
                "correct": correct
            })

    cv2.putText(frame, f"Predicted: {prediction_text}", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"You said: {expected_letter}", (30, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    cv2.imshow("Gesture Recognition", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    if 65 <= key <= 90 or 97 <= key <= 122:
        expected_letter = chr(key).upper()

cam.release()
cv2.destroyAllWindows()

log_df = pd.DataFrame(log)
log_df.to_csv("gesture_project/prediction_log.csv", index=False)

if len(log_df) > 0 and 'expected' in log_df.columns:
    checked = log_df[log_df["expected"].notna()]
    if len(checked) > 0:
        accuracy = checked["correct"].mean() * 100
        print(f"\nLive accuracy on labeled attempts: {accuracy:.1f}%")
        print(checked["expected"].value_counts())

print("Saved full log to gesture_project/prediction_log.csv")

#%%
import pandas as pd

df = pd.read_csv("gesture_project/prediction_log.csv")
labeled = df[df["expected"].notna()]

per_letter = labeled.groupby("expected").agg(
    attempts=("correct", "count"),
    correct=("correct", "sum")
)
per_letter["accuracy"] = (per_letter["correct"] / per_letter["attempts"] * 100).round(1)
per_letter = per_letter.sort_values("accuracy")

print(per_letter)

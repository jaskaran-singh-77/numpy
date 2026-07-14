#%%
import cv2
import numpy as np

# ============================================
# Experiment 1: Live webcam feed
# Press 'q' to quit
# ============================================
def live_webcam():
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        cv2.imshow("Camera", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()


# ============================================
# Experiment 2: Capture and edit a frame
# Windows close automatically after 5 seconds
# ============================================
def edit_frame():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()
    
    # Make it darker
    dark_frame = frame // 2
    
    cv2.imshow("Original", frame)
    cv2.imshow("Darker", dark_frame)
    cv2.waitKey(15000)  # Auto-close after 5 seconds
    cv2.destroyAllWindows()


# ============================================
# Experiment 3: Create a fake colored frame
# ============================================
def fake_frame():
    fake_frame = np.zeros((300, 400, 3), dtype=np.uint8)
    fake_frame[:, :] = [255, 100, 50]  # Blue-greenish color
    
    cv2.imshow("Fake Frame", fake_frame)
    cv2.waitKey(5000)
    cv2.destroyAllWindows()


# ============================================
# Experiment 4: Draw shapes
# ============================================
def draw_shapes():
    canvas = np.zeros((400, 400, 3), dtype=np.uint8)
    canvas[200, :] = [255, 255, 255]  # Horizontal white line
    canvas[:, 200] = [255, 255, 255]  # Vertical white line
    
    cv2.imshow("Cross", canvas)
    cv2.waitKey(5000)
    cv2.destroyAllWindows()


# ============================================
# Run ONE experiment at a time
# Comment/uncomment the one you want to run
# ============================================
if __name__ == "__main__":
    # live_webcam()    # Uncomment to run
    edit_frame()       # Currently active
    # fake_frame()     # Uncomment to run
    # draw_shapes()    # Uncomment to run

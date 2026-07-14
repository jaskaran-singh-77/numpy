import cv2
import numpy as np

# ============================================
# Capture ONE frame from webcam
# ============================================
cap = cv2.VideoCapture(0)
ret, frame = cap.read()
cap.release()

if not ret:
    print("Failed to capture frame!")
    exit()

print("Frame captured! Running effects one by one...")
print("Press any key to go to the NEXT effect.")
print("==========================================")

# ============================================
# Helper function - shows ONE window at a time
# ============================================
def show(title, img):
    cv2.imshow(title, img)
    print(f"Showing: {title}")
    cv2.waitKey(0)          # Wait for key press
    cv2.destroyAllWindows() # Close before next one

# ============================================
# 1. Original
# ============================================
show("1. Original", frame)

# ============================================
# 2. Darker
# ============================================
darker = frame // 4
show("2. Darker", darker)

# ============================================
# 3. Brighter
# ============================================
brighter = np.clip(frame + 80, 0, 255).astype(np.uint8)
show("3. Brighter", brighter)

# ============================================
# 4. Grayscale (Black & White)
# ============================================
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
show("4. Grayscale", gray)

# ============================================
# 5. Negative (Inverted Colors)
# ============================================
negative = 255 - frame
show("5. Negative", negative)

# ============================================
# 6. Mirror (Flip Horizontal)
# ============================================
mirrored = cv2.flip(frame, 1)
show("6. Mirrored", mirrored)

# ============================================
# 7. Blur
# ============================================
blurred = cv2.GaussianBlur(frame, (25, 25), 0)
show("7. Blurred", blurred)

# ============================================
# 8. Edge Detection
# ============================================
edges = cv2.Canny(frame, 100, 200)
show("8. Edge Detection", edges)

# ============================================
# 9. Pixelated (Minecraft Effect)
# ============================================
small = cv2.resize(frame, (frame.shape[1]//20, frame.shape[0]//20))
pixelated = cv2.resize(small, (frame.shape[1], frame.shape[0]), interpolation=cv2.INTER_NEAREST)
show("9. Pixelated", pixelated)

# ============================================
# 10. Sepia (Old Photo)
# ============================================
sepia = frame.copy().astype(np.float32)
sepia_out = np.zeros_like(sepia)
sepia_out[:,:,0] = sepia[:,:,2]*0.272 + sepia[:,:,1]*0.534 + sepia[:,:,0]*0.131
sepia_out[:,:,1] = sepia[:,:,2]*0.349 + sepia[:,:,1]*0.686 + sepia[:,:,0]*0.168
sepia_out[:,:,2] = sepia[:,:,2]*0.393 + sepia[:,:,1]*0.769 + sepia[:,:,0]*0.189
sepia_out = np.clip(sepia_out, 0, 255).astype(np.uint8)
show("10. Sepia (Old Photo)", sepia_out)

# ============================================
# 11. With Drawings
# ============================================
annotated = frame.copy()
h, w = frame.shape[:2]
cv2.rectangle(annotated, (50, 50), (200, 200), (0, 255, 0), 3)
cv2.circle(annotated, (w//2, h//2), 80, (255, 0, 0), 4)
cv2.line(annotated, (0, 0), (w, h), (0, 0, 255), 3)
cv2.putText(annotated, "OpenCV!", (100, h-50),
            cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
show("11. With Drawings", annotated)

print("==========================================")
print("All effects done!")

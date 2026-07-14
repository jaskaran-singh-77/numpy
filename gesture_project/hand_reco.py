#%%
# import mediapipe as mp
# import cv2



# mp_hands = mp.solutions.hands
# for i in dir(mp_hands):
#     print(i)
# mp_draw = mp.solutions.drawing_utils
# hands=mp_hands.Hands()
# for i in dir(hands):
#     print(i)



# cam=cv2.VideoCapture(0)




# while True:
#     ret,frame=cam.read()
#     if not ret:          # if camera failed
#         print("Camera error!")
#         break    
#     rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#     result = hands.process(rgb)
#     # print(type(result))
#     # for i in dir(result):
#     #     print(i)
#     if result.multi_hand_landmarks:
#         for i in result.multi_hand_landmarks:
#             mp_draw.draw_landmarks(frame,i,mp_hands.HAND_CONNECTIONS)
    
  
        
        
#     if result.multi_hand_landmarks:
#         hand = result.multi_hand_landmarks[0]   # first hand
#         point = hand.landmark[8]                # index finger tip
    
#         print(type(hand))    # NormalizedLandmarkList
#         print(type(point))   # NormalizedLandmark
#         print(type(point.x)) # float
    
#         print(point.x)       # 0.34
#         print(point.y)       # 0.71
#         print(point.z)       # -0.02


            
#     else:
#         print("OUTPUT → no hand detected")
#     cv2.imshow("Hand Detection", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cam.release()
# cv2.destroyAllWindows()

import mediapipe as mp
import cv2
mp_hand=mp.solutions.hands
# for i in dir(mp_hand):
#     print(i)
hands=mp_hand.Hands(static_image_mode=False)
# for i in dir(hands):
#     print(i)
mp_draw=mp.solutions.drawing_utils
# for i in dir(mp_draw):
#     print(i)



# cv2.imshow(hart,frame)
# print(result.multi_hand_landmarks)
# if cv2.waitKey(1) & 0xFF == ord('q'):
#      break


cam=cv2.VideoCapture(0)
while True:
    ret,frame=cam.read()
    rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    result=hands.process(rgb)
    if result.multi_hand_landmarks:
        print(type(result.multi_hand_landmarks))
        for i in result.multi_hand_landmarks:
            data=result.multi_hand_landmarks.landmark
        
        
        for i in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame,
                i,
                mp_hand.HAND_CONNECTIONS
                )
    cv2.imshow("heard",frame)
    if cv2.waitKey(1)&0xFF==ord("q"):
            break
cv2.destroyAllWindows()
cam.release()

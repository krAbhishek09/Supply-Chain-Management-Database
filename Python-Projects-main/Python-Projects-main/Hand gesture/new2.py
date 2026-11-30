import cv2
import mediapipe as mp
import pyautogui
import time
import os

# Path to your PowerPoint presentation
ppt_path = 'C:\\Users\\Hp\\OneDrive\\Desktop\\ppt.pptx'

# Open PowerPoint presentation
os.startfile(ppt_path)
time.sleep(5)  # Wait for PowerPoint to open

# Send "F5" key to start the slideshow
pyautogui.press('f5')

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Initialize video capture
cap = cv2.VideoCapture(0)

prev_x_left = None
prev_x_right = None
gesture_threshold = 50  # Threshold for detecting swipe
gesture_cooldown = 1  # Cooldown time in seconds
last_gesture_time = time.time()

while True:
    success, img = cap.read()
    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(img_rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks, handedness in zip(result.multi_hand_landmarks, result.multi_handedness):
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Get the label of the hand (Left or Right)
            hand_label = handedness.classification[0].label
            
            # Get the x-coordinate of the wrist (landmark 0)
            wrist_x = hand_landmarks.landmark[0].x * img.shape[1]
            
            if hand_label == "Left":
                if prev_x_left is not None:
                    if time.time() - last_gesture_time > gesture_cooldown:
                        if wrist_x - prev_x_left > gesture_threshold:
                            print("Swipe Right with Left Hand")
                            pyautogui.press('right')
                            last_gesture_time = time.time()
                        prev_x_left = wrist_x
            elif hand_label == "Right":
                if prev_x_right is not None:
                    if time.time() - last_gesture_time > gesture_cooldown:
                        if prev_x_right - wrist_x > gesture_threshold:
                            print("Swipe Left with Right Hand")
                            pyautogui.press('left')
                            last_gesture_time = time.time()
                        prev_x_right = wrist_x

    cv2.imshow("Hand Tracking", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
hands.close()

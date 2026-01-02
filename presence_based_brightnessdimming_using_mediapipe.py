import cv2
import time
import numpy as np
import mediapipe as mp
import screen_brightness_control as sbc

BRIGHTNESS_HIGH = 100
BRIGHTNESS_LOW = 20

NO_HAND_TIMEOUT = 1.0  # seconds


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

mp_draw = mp.solutions.drawing_utils


brightness_state = None
last_hand_seen_time = time.time()


cap = cv2.VideoCapture(0)
print("[INFO] MediaPipe gesture control started. Press ESC to exit.")


while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip for natural interaction
    frame = cv2.flip(frame, 1)

    # Convert BGR → RGB (MediaPipe requirement)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    hand_detected = False

    if results.multi_hand_landmarks:
        hand_detected = True
        last_hand_seen_time = time.time()

        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Get landmark coordinates
            landmarks = hand_landmarks.landmark

            # Finger tip and base landmarks
            finger_tips = [8, 12, 16, 20]     # index, middle, ring, pinky
            finger_bases = [5, 9, 13, 17]

            open_fingers = 0

            for tip, base in zip(finger_tips, finger_bases):
                if landmarks[tip].y < landmarks[base].y:
                    open_fingers += 1

            # Palm open → brightness up
            if open_fingers >= 3 and brightness_state != "bright":
                sbc.set_brightness(BRIGHTNESS_HIGH)
                brightness_state = "bright"
                print("[ACTION] Palm Open → Brightness UP")

            # Fist → brightness down
            elif open_fingers <= 1 and brightness_state != "dim":
                sbc.set_brightness(BRIGHTNESS_LOW)
                brightness_state = "dim"
                print("[ACTION] Fist → Brightness DOWN")


    if not hand_detected:
        if time.time() - last_hand_seen_time > NO_HAND_TIMEOUT:
            if brightness_state != "dim":
                sbc.set_brightness(BRIGHTNESS_LOW)
                brightness_state = "dim"
                print("[ACTION] No hand → Brightness DOWN")

    cv2.imshow("MediaPipe Gesture Brightness Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
print("[INFO] Gesture control stopped.")

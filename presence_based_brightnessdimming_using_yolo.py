import cv2
import time
from ultralytics import YOLO
import screen_brightness_control as sbc


# YOLO model (lightweight, fast)
MODEL_PATH = "yolov8n.pt"

# Bounding box area thresholds (TUNE THESE)
OPEN_PALM_AREA = 12000     # palm open → big box
CLOSED_FIST_AREA = 6000    # fist → small box

# Brightness values
BRIGHTNESS_HIGH = 100
BRIGHTNESS_LOW = 20

# No-hand timeout (seconds)
NO_HAND_TIMEOUT = 1.0

# Load YOLO model
model = YOLO(MODEL_PATH)

# Open webcam
cap = cv2.VideoCapture(0)

# Track last known system state
brightness_state = None  # "bright" or "dim"

# Track when hand was last detected
last_hand_seen_time = time.time()

print("[INFO] Gesture control started. Press ESC to exit.")


while True:
    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Camera not accessible.")
        break

    # Assume no hand detected at start of frame
    hand_detected = False

    # Run YOLO inference on current frame
    results = model(frame, conf=0.5)

    # Loop through YOLO detections
    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]

            if label == "person":
                hand_detected = True
                last_hand_seen_time = time.time()

                # Bounding box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                area = (x2 - x1) * (y2 - y1)

                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2),
                              (0, 255, 0), 2)

                cv2.putText(frame,
                            f"Area: {area}",
                            (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 255, 0),
                            2)


                # Open palm → brightness up
                if area > OPEN_PALM_AREA and brightness_state != "bright":
                    sbc.set_brightness(BRIGHTNESS_HIGH)
                    brightness_state = "bright"
                    print("[ACTION] Open palm → Brightness UP")

                # Closed fist → brightness down
                elif area < CLOSED_FIST_AREA and brightness_state != "dim":
                    sbc.set_brightness(BRIGHTNESS_LOW)
                    brightness_state = "dim"
                    print("[ACTION] Closed fist → Brightness DOWN")


    time_since_last_hand = time.time() - last_hand_seen_time

    if not hand_detected and time_since_last_hand > NO_HAND_TIMEOUT:
        if brightness_state != "dim":
            sbc.set_brightness(BRIGHTNESS_LOW)
            brightness_state = "dim"
            print("[ACTION] No hand detected → Brightness DOWN")

    # Display output window
    cv2.imshow("YOLO Gesture Brightness Control", frame)

    # Exit on ESC key
    if cv2.waitKey(1) & 0xFF == 27:
        break


cap.release()
cv2.destroyAllWindows()
print("[INFO] Gesture control stopped.")

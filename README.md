Gesture-Based Screen Brightness Control

YOLO vs MediaPipe — A Comparative System Design Study

Author

Dhakshesh Sivakesh
(Mechatronics & Automation | Robotics + AI)

Project Overview

This project implements a gesture-controlled screen brightness system using a webcam feed and computer vision.

Two independent implementations are provided:

YOLO-based approach — object-detection-driven (learning prototype)

MediaPipe-based approach — landmark-driven (production-correct)

The goal is not just functionality, but to demonstrate correct tool selection for different computer-vision problems.

Problem Statement

Control system screen brightness using hand gestures:

Open palm → Increase brightness

Closed fist → Reduce brightness

No hand detected → Auto-dim screen

System Architecture
Camera
  ↓
Vision Model
  ↓
Gesture Logic
  ↓
State Machine
  ↓
OS Brightness Control

Approach 1 — YOLO (Bounding-Box Based)
How it works

YOLOv8 detects objects in the frame

Bounding box area is used as a heuristic for hand openness

Larger box → open palm

Smaller box → closed fist

Strengths

Fast inference

Excellent for object detection & surveillance

Useful for learning real-time AI pipelines

Limitations

No finger-level detail

Sensitive to distance and scale

Requires custom training for reliable hand detection

Gesture inference is approximate

Verdict

YOLO is not ideal for gesture recognition, but useful for system-integration learning and defense-style perception pipelines.

Approach 2 — MediaPipe Hands (Landmark Based)
How it works

MediaPipe detects 21 hand landmarks

Finger openness is determined geometrically

Gesture classification uses anatomical relationships

Strengths

High precision

No training required

Robust to scale, orientation, and distance

Designed specifically for hand gesture recognition

Limitations

Not suitable for general object detection

Task-specific (hands only)

Verdict

MediaPipe is the correct tool for gesture recognition and HMI systems.

Engineering Insight

Choosing the correct model matters more than model complexity.
YOLO answers where an object is.
MediaPipe answers how a hand is shaped.

Features Implemented

Real-time webcam processing

Gesture classification

State-based brightness control

No-hand timeout handling

Flicker-free transitions

Installation
pip install -r requirements.txt


MediaPipe requires Python 3.10 on Windows.

Usage
YOLO version
py -3.10 yolo_version/gesture_brightness_yolo.py

MediaPipe version
py -3.10 mediapipe_version/gesture_brightness_mediapipe.py

Future Improvements

Convert to ROS2 node

Add gesture smoothing via FSM

Integrate with robotics teleoperation

Extend to multi-gesture control

Why This Project Matters

This project demonstrates:

System-level thinking

Correct AI model selection

Real-time perception pipelines

Robust state handling

Practical human–machine interaction design

License

MIT License
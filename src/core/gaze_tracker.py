import cv2
import numpy as np

# Key landmarks for head orientation
NOSE_TIP = 1
LEFT_CHEEK = 234
RIGHT_CHEEK = 454

class GazeTracker:
    def __init__(self, yaw_threshold=15):
        self.yaw_threshold = yaw_threshold

    def estimate_gaze(self, frame, face_landmarks):
        h, w, _ = frame.shape

        nose = face_landmarks[NOSE_TIP]
        left = face_landmarks[LEFT_CHEEK]
        right = face_landmarks[RIGHT_CHEEK]

        nose_x = nose.x * w
        left_x = left.x * w
        right_x = right.x * w

        face_width = right_x - left_x
        nose_offset = (nose_x - left_x) / face_width

        yaw = (nose_offset - 0.5) * 60  # approx degrees

        if yaw > self.yaw_threshold:
            direction = "LOOKING RIGHT"
        elif yaw < -self.yaw_threshold:
            direction = "LOOKING LEFT"
        else:
            direction = "LOOKING CENTER"

        cv2.putText(
            frame,
            f"Gaze: {direction}",
            (20, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

        return frame, direction

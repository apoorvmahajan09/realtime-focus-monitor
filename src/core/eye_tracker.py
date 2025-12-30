import numpy as np
import cv2

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

class EyeTracker:
    def __init__(self):
        self.blink_threshold = 0.20
        self.blink_frames = 0
        self.total_blinks = 0

    def _euclidean(self, p1, p2):
        return np.linalg.norm(p1 - p2)

    def _eye_aspect_ratio(self, eye_points):
        p1, p2, p3, p4, p5, p6 = eye_points

        vertical1 = self._euclidean(p2, p6)
        vertical2 = self._euclidean(p3, p5)
        horizontal = self._euclidean(p1, p4)

        ear = (vertical1 + vertical2) / (2.0 * horizontal)
        return ear

    def process(self, frame, face_landmarks):
        h, w, _ = frame.shape

        left_eye = []
        right_eye = []

        for idx in LEFT_EYE:
            lm = face_landmarks[idx]
            left_eye.append(np.array([lm.x * w, lm.y * h]))

        for idx in RIGHT_EYE:
            lm = face_landmarks[idx]
            right_eye.append(np.array([lm.x * w, lm.y * h]))

        left_ear = self._eye_aspect_ratio(left_eye)
        right_ear = self._eye_aspect_ratio(right_eye)

        avg_ear = (left_ear + right_ear) / 2.0

        if avg_ear < self.blink_threshold:
            self.blink_frames += 1
        else:
            if self.blink_frames >= 2:
                self.total_blinks += 1
            self.blink_frames = 0

        cv2.putText(
            frame,
            f"EAR: {avg_ear:.2f}  Blinks: {self.total_blinks}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        return frame, avg_ear

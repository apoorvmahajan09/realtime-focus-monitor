import cv2

class FocusMonitor:
    def __init__(self):
        self.closed_eye_frames = 0
        self.drowsy_threshold = 15

    def evaluate(self, frame, face_present, ear):
        status = "FOCUSED"

        if not face_present:
            status = "DISTRACTED"
        else:
            if ear < 0.20:
                self.closed_eye_frames += 1
            else:
                self.closed_eye_frames = 0

            if self.closed_eye_frames > self.drowsy_threshold:
                status = "DROWSY"

        color = {
            "FOCUSED": (0, 255, 0),
            "DISTRACTED": (0, 165, 255),
            "DROWSY": (0, 0, 255)
        }[status]

        cv2.putText(
            frame,
            f"STATUS: {status}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            color,
            3
        )

        return frame, status

import cv2

from src.core.face_detector import FaceDetector
from src.core.eye_tracker import EyeTracker
from src.core.focus_monitor import FocusMonitor
from src.utils.focus_analytics import FocusAnalytics
from src.core.gaze_tracker import GazeTracker
from src.utils.session_logger import SessionLogger


def main():
    cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

    face_detector = FaceDetector()
    eye_tracker = EyeTracker()
    focus_monitor = FocusMonitor()
    analytics = FocusAnalytics()
    gaze_tracker = GazeTracker()
    logger = SessionLogger()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # ---------- Face Detection ----------
        result = face_detector.detect(frame)
        face_present = bool(result.face_landmarks)

        # ---------- Eye Tracking ----------
        if face_present:
            frame = face_detector.draw_landmarks(frame, result)
            frame, ear = eye_tracker.process(frame, result.face_landmarks[0])
        else:
            ear = 0.0

        # ---------- Gaze Detection ----------
        if face_present:
            frame, gaze = gaze_tracker.estimate_gaze(
                frame, result.face_landmarks[0]
            )
        else:
            gaze = "NO FACE"

        if gaze != "LOOKING CENTER" and gaze != "NO FACE":
            cv2.putText(
                frame,
                "ATTENTION AWAY",
                (20, 200),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        # ---------- Focus State ----------
        frame, status = focus_monitor.evaluate(frame, face_present, ear)

        # ---------- Analytics ----------
        focus_percent = analytics.update(status)
        logger.log(focus_percent)

        cv2.putText(
            frame,
            f"Session Focus: {focus_percent:.1f}%",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        # ---------- Display ----------
        cv2.imshow("Real-Time Focus Monitor", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    # ---------- Save Session Report ----------
    logger.save()


if __name__ == "__main__":
    main()
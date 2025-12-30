# Real-Time Focus Monitor using Face & Eye Tracking

## 1. Project Overview
The Real-Time Focus Monitor is a computer vision–based system that analyzes a user’s attention in real time using a webcam. It detects facial landmarks, tracks eye behavior, estimates gaze direction, and computes a quantitative focus score over time.

The system is designed for online learning environments, remote work monitoring, and attention analysis with drowsiness detection. This project uses classical computer vision and rule-based logic, making it explainable, efficient, and suitable for real-time use without training custom machine learning models.

## 2. Key Features
- Real-time face detection using MediaPipe Face Landmarker  
- Eye landmark isolation and blink detection  
- Eye Aspect Ratio (EAR)–based drowsiness detection  
- Head-pose–based gaze direction detection  
- Focus state classification: FOCUSED, DISTRACTED, DROWSY  
- Live session focus percentage  
- Automatic CSV report generation  
- Focus vs Time graph at session end  

## 3. Technology Stack
Component and technology used in this project are as follows:  
Programming Language: Python 3.11  
Computer Vision: OpenCV  
Face and Landmark Detection: MediaPipe Tasks API  
Numerical Computation: NumPy  
Analytics and Visualization: Pandas, Matplotlib  
IDE: VS Code  
Operating System: macOS  

## 4. Project Structure
The project follows a modular and clean structure. The root directory contains main.py, requirements.txt, and README.md. A models directory stores the face_landmarker.task file. The src directory contains two subdirectories: core and utils. The core directory includes face_detector.py, eye_tracker.py, gaze_tracker.py, and focus_monitor.py. The utils directory includes focus_analytics.py and session_logger.py. A logs directory stores session_focus.csv and focus_plot.png. The virtual environment is maintained in the venv directory.

## 5. System Architecture
The system starts with webcam input, followed by face detection using MediaPipe. Facial landmarks consisting of 468 points are extracted. These landmarks are used in parallel for eye tracking, gaze tracking, and face presence detection. Eye tracking computes blink detection and EAR. Gaze tracking estimates head orientation. Face presence determines distraction. All signals feed into a focus classification module, which passes data to a focus analytics engine that produces a CSV report and a focus-over-time graph.

## 6. Methodology

### 6.1 Face Detection
MediaPipe Face Landmarker (Tasks API) is used to detect 468 facial landmarks in real time. The approach is robust to lighting changes and head movement and works efficiently on CPU.

### 6.2 Eye Tracking and Blink Detection
Eye landmarks are extracted from facial landmarks. Eye Aspect Ratio (EAR) is computed using the formula: EAR = (distance between vertical eye landmarks) divided by (twice the distance between horizontal eye landmarks). When EAR drops below a predefined threshold for consecutive frames, the system detects a blink or prolonged eye closure, indicating drowsiness.

### 6.3 Gaze Direction Detection
Head pose is approximated using nose and cheek landmarks. Horizontal displacement of the nose relative to face width estimates yaw angle. Based on this, gaze is classified as LOOKING CENTER, LOOKING LEFT, or LOOKING RIGHT.

### 6.4 Focus Classification Logic
If the face is not detected, the state is classified as DISTRACTED. If the eyes remain closed for a prolonged duration, the state is classified as DROWSY. If the face is present and eyes are open, the state is classified as FOCUSED. This rule-based logic ensures interpretability and reliability.

## 7. Focus Scoring and Analytics
Each frame is assigned a numeric focus score. FOCUSED is scored as 1.0, DROWSY as 0.2, and DISTRACTED as 0.0. These values are aggregated over time to compute a session-level focus percentage. The results are logged as session_focus.csv and focus_plot.png.

## 8. How to Run the Project
Create a Python 3.11 virtual environment, activate it, and install dependencies using requirements.txt. Run the project using python main.py. Press the q key to end the session. The CSV report and focus graph are generated automatically.

## 9. Results
The system provides real-time feedback on user attention, quantitative evaluation through focus percentage, and visual trend analysis using a focus-over-time graph.

## 10. Applications
This system can be applied to online education monitoring, remote work productivity analysis, driver drowsiness detection with extensions, and behavioral analytics.

## 11. Limitations and Future Work
Gaze estimation is head-pose based rather than pupil-based. The system currently supports single-face tracking only. Future enhancements include multi-face support, machine learning–based focus classification, UI dashboards, and cloud-based analytics.

## 12. Conclusion
This project demonstrates how computer vision and human behavioral cues can be combined to build a real-time focus monitoring system. The system is efficient, explainable, and suitable for real-world deployment.

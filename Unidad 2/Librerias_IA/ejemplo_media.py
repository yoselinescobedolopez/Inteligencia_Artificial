import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python.vision import HandLandmarker, HandLandmarkerOptions, RunningMode

# Ruta del task que descargue
MODEL_PATH = "models/hand_landmarker.task"

options = HandLandmarkerOptions(
    base_options=python.BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=RunningMode.VIDEO,  
    min_hand_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)

detector = HandLandmarker.create_from_options(options)

# Abre la camnara
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)

    timestamp_ms = int(cv2.getTickCount() / cv2.getTickFrequency() * 1000)

    # Detecta las manos
    results = detector.detect_for_video(mp_image, timestamp_ms=timestamp_ms)

    # Dibuja los puntos de las manos
    if results.hand_landmarks:
        for hand in results.hand_landmarks:          
            for point in hand:
                x = int(point.x * frame.shape[1])
                y = int(point.y * frame.shape[0])
                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

    # Mostrar la cámara
    cv2.imshow("MediaPipe Hands", frame)

    # Se sale con la tecla 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
import cv2
from ..config import FRAME_SKIP

def start_camera(callback):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera")
        return

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame")
            break

        cv2.imshow("AI Vision Camera", frame)

        frame_count += 1

        if frame_count % FRAME_SKIP == 0:
            try:
                callback(frame)
            except Exception as e:
                print(f"Error in callback: {e}")

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
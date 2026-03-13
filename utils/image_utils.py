import cv2

def resize_frame(frame, width=640):
    if frame.shape[1] == 0:
        return frame
    return cv2.resize(frame, (width, int(frame.shape[0] * width / frame.shape[1])))
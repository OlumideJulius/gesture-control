import cv2
import numpy as np

cap = cv2.VideoCature(0)
if not cap.isOpened():
    print("Error: Coud not open webcam")
    exit()
while True:

    ret,frame = cap.read()
    if not ret:
        print("Error: could not capture image.")
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_skin = np.array([0, 20, 70], dtype=np.unit8)
    upper_skin = np.array([20, 255, 255], dtype=np.unit8)

    mask = cv2.inRange(hsv, lower_skin, upper_skin)

    result = cv2.bitwise_and(frame, frame, mask=mask)
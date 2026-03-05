import cv2
import numpy as np

cap = cv2.VideoCapture(1)

while True:

    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_black = np.array([0, 0, 0])
    upper_black = np.array([100, 100, 100])  

    mask = cv2.inRange(hsv, lower_black, upper_black)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    height, width = frame.shape[:2]   

    center_x = width // 2
    center_y = height // 2

    square_size = 200                 

    top_left = (center_x - square_size // 2,
                center_y - square_size // 2)

    bottom_right = (center_x + square_size // 2,
                    center_y + square_size // 2)

    cv2.rectangle(frame, top_left, bottom_right, (0, 0, 0))

    if contours:   

        largest = max(contours, key=cv2.contourArea)

        if cv2.contourArea(largest) > 2000:

            x, y, w, h = cv2.boundingRect(largest)

            cx = x + w // 2
            cy = y + h // 2

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

            if (top_left[0] <= cx <= bottom_right[0] and
                top_left[1] <= cy <= bottom_right[1]):

                cv2.putText(frame, "INSIDE",
                            (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 255, 0),
                            2)
            else:
                cv2.putText(frame, "OUTSIDE",
                            (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 0, 255),
                            2)

    cv2.imshow("v3 hsvv", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break   

cap.release()            
cv2.destroyAllWindows()
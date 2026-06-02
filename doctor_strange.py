# Doctor Strange Magic Hands (Python Version)
# Run in PyCharm
# Install first:
# pip install opencv-python mediapipe

import cv2
import mediapipe as mp
import math

# Setup
cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2)
mp_draw = mp.solutions.drawing_utils

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    hand_points = []

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:

            # Palm center point
            x = int(hand_landmarks.landmark[9].x * w)
            y = int(hand_landmarks.landmark[9].y * h)

            hand_points.append((x, y))

            # Magic Circle
            cv2.circle(frame, (x, y), 60, (0, 140, 255), 4)
            cv2.circle(frame, (x, y), 30, (0, 200, 255), 2)

            # Rays
            for i in range(8):
                angle = i * 45
                x2 = int(x + 60 * math.cos(math.radians(angle)))
                y2 = int(y + 60 * math.sin(math.radians(angle)))
                cv2.line(frame, (x, y), (x2, y2), (0, 180, 255), 2)

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # Beam between hands
    if len(hand_points) == 2:
        cv2.line(frame, hand_points[0], hand_points[1], (0, 150, 255), 8)

    cv2.imshow("Doctor Strange Magic", frame)

    if cv2.waitKey(1) & 0xFF == 27:   # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
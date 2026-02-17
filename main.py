import cv2
from hand_tracker import HandTracker
from canvas import Canvas

cap = cv2.VideoCapture(0)

tracker = HandTracker()
canvas = Canvas()

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    img = tracker.find_hands(img)
    canvas.initialize(img)
    img = canvas.draw_buttons(img)


    positions = tracker.get_positions(img)

    selection_mode = False
    point = None

    if positions:
        index = positions[8][1], positions[8][2]
        middle = positions[12][1], positions[12][2]

        # If both fingers up → selection mode
        if abs(index[1] - middle[1]) < 40:
            selection_mode = True

        point = index

    img = canvas.draw(img, point, selection_mode)

    cv2.imshow("Virtual Air Writer PRO", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

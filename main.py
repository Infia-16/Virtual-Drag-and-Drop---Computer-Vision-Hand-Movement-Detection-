import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector(detectionCon=0.8)


# Rectangle parameters
rect_center = [200, 200]
rect_size = [200, 200]  # width, height
drag = False
rect_color = (0, 0, 255)  # Red by default

while True:
    success, img = cap.read()
    if not success:
        continue

    hands, img = detector.findHands(img)


    if hands:
        lmlist = hands[0]['lmList']
        if lmlist:
            x, y = lmlist[8][0], lmlist[8][1]  # Index finger tip
            # Check if index finger is inside rectangle
            if (rect_center[0] - rect_size[0]//2 < x < rect_center[0] + rect_size[0]//2 and
                rect_center[1] - rect_size[1]//2 < y < rect_center[1] + rect_size[1]//2):
                drag = True
                rect_color = (0, 255, 0)  # Green when dragging
                rect_center = [x, y]
            else:
                drag = False
                rect_color = (0, 0, 255)  # Red when not dragging
        else:
            drag = False
            rect_color = (0, 0, 255)
    else:
        drag = False
        rect_color = (0, 0, 255)

    # Draw rectangle
    x1 = rect_center[0] - rect_size[0]//2
    y1 = rect_center[1] - rect_size[1]//2
    x2 = rect_center[0] + rect_size[0]//2
    y2 = rect_center[1] + rect_size[1]//2
    cv2.rectangle(img, (x1, y1), (x2, y2), rect_color, cv2.FILLED)

    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

cap.release()
cv2.destroyAllWindows()

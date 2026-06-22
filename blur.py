import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
detector = HandDetector(maxHands=1, detectionCon=0.5)

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    hands, frame = detector.findHands(frame, draw=True) 

    peace_detected = False

    if hands:
        hand1 = hands[0]
        fingers = detector.fingersUp(hand1)
        
        if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
            peace_detected = True

    if peace_detected:
        frame = cv2.GaussianBlur(frame, (61, 61), 0)
        cv2.putText(frame, "PEACE BLUR ACTIVE", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Peace Blur", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
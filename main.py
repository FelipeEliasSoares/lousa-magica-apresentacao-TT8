import cv2
from cvzone.HandTrackingModule import HandDetector

video = cv2.VideoCapture(0)
video.set(3, 1280)
video.set(4, 720)

detector = HandDetector(maxHands=1, detectionCon=0.7)
desenho = []

while True:
    check, img = video.read()
    img = cv2.flip(img, 1)  

    hands, img = detector.findHands(img, draw=True)

    if hands:
        hand = hands[0]
        lmlist = hand['lmList']
        dedos = detector.fingersUp(hand)
        dedosLev = dedos.count(1)

        if dedosLev == 1:
            x, y = lmlist[8][0:2]
            cv2.circle(img, (x, y), 15, (0, 0, 255), cv2.FILLED)
            desenho.append((x, y))
        elif dedosLev == 3:
            desenho = []
        else:
            desenho.append((0, 0))

    for i, (x, y) in enumerate(desenho):
        if x == 0 and y == 0:
            continue
        cv2.circle(img, (x, y), 10, (0, 0, 255), cv2.FILLED)
        if i > 0:
            ax, ay = desenho[i - 1]
            if ax != 0 and ay != 0:
                cv2.line(img, (x, y), (ax, ay), (0, 0, 255), 20)

    cv2.imshow('Img', img)
    if cv2.waitKey(1) == 27:  # ESC key
        break

video.release()
cv2.destroyAllWindows()

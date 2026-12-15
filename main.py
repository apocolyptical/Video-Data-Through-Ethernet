import pickle
import cv2

cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()

    cv2.imshow('frame', frame)

    dumpedFrame = pickle.dumps(frame)

    print(len(dumpedFrame))
    

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
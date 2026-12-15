import socket
import pickle 
import cv2
import threading
from time import sleep

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect(("Change this with Server IP", 1234))

frameSize = 921766

def trackFPS():
    sleep(1)
    print(FPS)

FPS = 0
trackerStarted = False
FPSTracker = threading.Thread(target=trackFPS)

while True:
    if not trackerStarted:
        FPSTracker.start()
        trackerStarted = True

    frame = b''

    while len(frame) < int(frameSize):
        data = c.recv(2048) #16384
        frame += data

    frame = pickle.loads(frame)
    print("FRAME COMMENCE")

    cv2.imshow('frame', frame)
    FPS += 1

    if cv2.waitKey(1) == ord('q'):
        break

    c.send('got it'.encode('utf-8'))


c.close()
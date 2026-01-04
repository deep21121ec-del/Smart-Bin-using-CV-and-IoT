import os
import cvzone
from cvzone.ClassificationModule import Classifier
import cv2
import pygame
pygame.mixer.init()
import serial
import time
ser = serial.Serial('COM3', 115200, timeout=1)
time.sleep(2)  # Give the Arduino time to initialize

classIDBin=0
bin=0
cap = cv2.VideoCapture(0)
Classifier = Classifier('Resources/Model/keras_model.h5', 'Resources/Model/labels.txt')

imgDArrow=cv2.imread('Resources/newBin.png',cv2.IMREAD_UNCHANGED)
imgDWaste=cv2.imread('Resources/newpic.png',cv2.IMREAD_UNCHANGED)

#Import all the Dbins images
imgDBinsList=[]
pathDFolderBins='Resources/DBins'
pathDList=os.listdir(pathDFolderBins)
for path in pathDList:
    imgDBinsList.append(cv2.imread(os.path.join(pathDFolderBins,path),cv2.IMREAD_UNCHANGED))

classDic={0:None,
          1:0,
          2:0,
          3:0,
          4:0,
          5:0,
          6:1,
          7:0,
          8:0,
          9:1,
          10:1,
          11:1,
          12:1,
          13:0,
          14:1,
          15:1,
          16:1,
          17:1,
          18:1,
          19:1,
          20:0,
          21:1,
          22:1,
          23:0,
          24:0,
          25:0,
          26:1,
          27:0}

while True:
    _, img = cap.read()
    imgDResize=cv2.resize(img,(619,407))
    imgDBackground=cv2.imread('Resources/newback.png')
    predection = Classifier.getPrediction(img)
    classID=predection[1]
    print(classID)
    if classID !=0:
        imgDBackground = cvzone.overlayPNG(imgDBackground, imgDWaste, (945, 150))
        imgDBackground = cvzone.overlayPNG(imgDBackground, imgDArrow, (1055, 406))
        classIDBin=classDic[classID]
        print("BIN",classIDBin)
        if classIDBin == 1:
            pygame.mixer.music.load("recycle.mp3")
        else:
            pygame.mixer.music.load("nonrecycle.mp3")
        pygame.mixer.music.play()
        time.sleep(1)
        #cv2.waitKey(200)

        ser.write(str(classIDBin).encode())
        imgDBackground = cvzone.overlayPNG(imgDBackground, imgDBinsList[classIDBin], (978, 520))
    imgDBackground[218:218+407,97:97+619]=imgDResize
    cv2.imshow("DOutput",imgDBackground)
    time.sleep(1.2)
    cv2.waitKey(1)

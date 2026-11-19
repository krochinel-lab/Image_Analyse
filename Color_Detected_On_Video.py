import numpy as np
import cv2 as cv

cap =cv.VideoCapture(0)
while True:
    bol,frame =cap.read()
    if bol :
    
            hsv_img =cv.cvtColor(frame,cv.COLOR_BGR2HSV)
            low_grün =np.array([10,100,100])
            up_grün =np.array([255,255,255])
            mask= cv.inRange(hsv_img,low_grün,up_grün,)
            masked=cv.bitwise_and(frame,frame,mask=mask)
            cv.imshow(" image masked",masked)
    
            if cv.waitKey(1) & 0xFF==ord('k'):
                break;
cap.release()
cv.destroyAllWindows()
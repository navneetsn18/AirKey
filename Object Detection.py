# Importing Modules
import cv2
import numpy as np

# Create bounds for the color
lowerBound = np.array([33,80,40])
upperBound = np.array([102,255,255])

# Capturing Video
cam = cv2.VideoCapture(0)

# Kernal Size to remove Noise
kernelOpen = np.ones((5,5))
kernelClose = np.ones((20,20))

# Define font
font = cv2.FONT_HERSHEY_SIMPLEX

# Loop up
print("[Info] Camera started...")
print("[Info] Session started...")
while True:
    # Grab image frame
    ret, img = cam.read()
    # Resize image frame (Faster processing)
    img = cv2.resize(img,(320,220))
    # Covert into HSV from BGR (Hue Saturation Value Format)
    imgHSV = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    # Filter range of values that are available in the pixels
    mask = cv2.inRange(imgHSV, lowerBound, upperBound)
    # Morphology (Noise Removal)
    maskOpen = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernelOpen)
    maskClose = cv2.morphologyEx(maskOpen, cv2.MORPH_CLOSE, kernelClose)

    # Find Contor and draw it
    major = cv2.__version__.split('.')[0]
    if major == '3':
        _, conts, h = cv2.findContours(maskClose, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    else:
        conts, h = cv2.findContours(maskClose, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(img,conts,-1,(255,0,0),3)

    # Draw a rectangle over the contor
    for i in range(len(conts)):
        x,y,w,h = cv2.boundingRect(conts[i])
        cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255), 2)
        cv2.putText(img, str(i+1),(x,y+h), font, 1,(0,255,255), 1)

    # Show the mask
    cv2.imshow("Image",img)
    cv2.imshow("Green Mask",mask)
    cv2.imshow("Green Mask Open",maskOpen)
    cv2.imshow("Green Mask Close",maskClose)

    # check if pressed key if esc
    key = cv2.waitKey(10) & 0xff
    # if key is escape destroy all windows
    if (key == 27):
        break
# Destoying windows
print("[Info] Camera Stopped...")
print("[Info] Session Stopped...")
cam.release()
cv2.destroyAllWindows() 
for i in range (1,5):
    cv2.waitKey(1)
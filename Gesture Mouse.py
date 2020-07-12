# Importing Modules
import cv2
import numpy as np
from pynput.mouse import Button, Controller
import wx

# Create mouse object
mouse = Controller()

# Create app
app = wx.App(False)

# Get screen width and height
(sx, sy) = wx.GetDisplaySize()

# Camera capture resoltution
(camx, camy) = (320, 240)

# Create bounds for the color
lowerBound = np.array([33,80,40])
upperBound = np.array([102,255,255])

# Capturing Video
cam = cv2.VideoCapture(0)

# Set the image size
cam.set(3,camx)
cam.set(4,camy)

# Kernal Size to remove Noise
kernelOpen = np.ones((5,5))
kernelClose = np.ones((20,20))


# Loop up
print("[Info] Camera started...")
print("[Info] Session started...")
while True:
    # Grab image frame
    ret, img = cam.read()
    # Resize image frame (Faster processing)
    # img = cv2.resize(img,(320,220))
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

    if len(conts) == 2:
        
        # Release the mouse button
        mouse.release(Button.left)

        # get cordinates of the two contors
        x1, y1, w1, h1 = cv2.boundingRect(conts[0])
        x2, y2, w2, h2 = cv2.boundingRect(conts[1])

        # Draw the rectangle
        cv2.rectangle(img,(x1, y1),(x1+w1, y1+h1),(255, 0, 0), 2)
        cv2.rectangle(img,(x2, y2),(x2+w2, y2+h2),(255, 0, 0), 2)

        # Get th co-ordinated of the line
        cx1 = x1+w1//2
        cy1 = y1+h1//2
        cx2  = x2+w2//2
        cy2 = y2+h2//2

        # Get the center if the line
        cx = (cx1 + cx2)//2
        cy = (cy1 + cy2)//2

        # Draw the line
        cv2.line(img, (cx1,cy1), (cx2, cy2),(255,0,0), 2)
        cv2.circle(img, (cx, cy), 2, ( 0,0,255),2)

        # Move the mouse
        mouse.position=(sx-(cx*sx//camx), cy*sy//camy)
        while mouse.position!=(sx-(cx*sx//camx), cy*sy//camy):
            pass

    elif (len(conts)==1):
        x, y, w, h = cv2.boundingRect(conts[0])
        cv2.rectangle(img,(x, y),(x+w, y+h),(255, 0, 0), 2)
        cx = (x + w)//2
        cy = (y + h)//2
        cv2.circle(img, (cx, cy), (w + h)//4, (0,0,255), 2)

        # Move the mouse
        mouse.position=(sx-(cx*sx//camx), cy*sy//camy)
        while mouse.position!=(sx-(cx*sx//camx), cy*sy//camy):
            pass
        mouse.press(Button.left)

    # Show the mask
    cv2.imshow("Image",img)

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
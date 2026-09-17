import cv2
import numpy as np
import time

RawVideo = cv2.VideoCapture("Invisible Man/Video/video.mp4")
Count = 0
Background = 0

for i in range(60):
    returnValue, Background = RawVideo.read()
    #this will read the video frame by frame and return the returnValue whether it was true(it was read), or false(if it wasn't read). It will also take the background. 60 means we are capturing the background in 60 frames.
    if not returnValue:
        continue

Background = np.flip(Background, axis = 1)
#We flip to give a mirror effect on the chroma shoot (greenscreen), and the axis = 1 means the video is in vertical format.

while RawVideo.isOpened():
    returnvalue, image = RawVideo.read()
    #it will return every frame, which is what image is. until it is not satisfied it will not stop.
    if not returnvalue:
        break
    #if the return value is empty is it will return a 0, or nothing.
    Count += 1
    image = np.flip(image, axis = 1)
    #the image is being flipped so the background is in front, and not the person. the Axis = 1 means it is horizontal.
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    #it converts the color to hsv colours, which cv2 can read and use.
    StartingRed = np.array([0, 40, 40])
    EndingRed = np.array([10, 255, 255])
    Mask1 = cv2.inRange(hsv, StartingRed, EndingRed)
    StartingRed2 = np.array([170, 40, 40])
    EndingRed2 = np.array([180, 255, 255])
    Mask2 = cv2.inRange(hsv, StartingRed2, EndingRed2)
    Mask1 += Mask2
    #this covers all the shades of red, which is what the cloth is made of, and removes it, pretty much removing it from the video and allowing this look of invisibility
    Mask1 = cv2.morphologyEx(Mask1, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8), iterations = 2)
    #this removes the unnesseccary data from the image (the colour red). in technical terms, removing the noise.
    Mask1 = cv2.dilate(Mask1, np.ones((3, 3), np.uint8), iterations = 1)
    #this will dilate (enlarge) the image to check if there is unneccessary data still in the image.
    Mask2 = cv2.bitwise_not(Mask1)
    #it will store the inversed (inbitwise) mask1 and storig into mask2, making it so every colour but red is stored in mask2.
    result1 = cv2.bitwise_and(Background, Background, mask = Mask1)
    result2 = cv2.bitwise_and(image, image, mask = Mask2)
    #these will results, first one combining backgrounds, and the second combining the image.
    FinalOutput = cv2.addWeighted(result1, 1, result2, 1, 0)
    #this will combine the images to a 1 to 1 ratio, which is why the ones are in front of the result variables. The 0 (which is false) will ensure the images are added no matter if they aren't the same.
    cv2.imshow("Invisible Man", FinalOutput)
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break

cv2.destroyAllWindows()
#it will destroy all windows

cv2.destroyAllWindows()
#it will destroy all windows

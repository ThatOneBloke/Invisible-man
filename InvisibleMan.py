import cv2
import numpy as np
import time

RawVideo = cv2.VideoCapture("Invisible Man/Video/video.mp4")
Count = 0
Background = 0

for i in range(60):
    returnValue, Backgorund = RawVideo.read()
    #this will read the video frame by frame and return the returnValue whether it was true(it was read), or false(if it wasn't read). It will also take the background.
    if not returnValue:
        continue

Bg = np.flip(Background, axis = 1)
#We flip to give a mirror effect on the chroma shoot (greenscreen), and the axis = 1 means the video is in vertical format.

while

cv2.waitKey(0)
#it will hold the window until the user presses a key
cv2.destroyAllWindows()
#it will destroy all windows
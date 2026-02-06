import cv2
import numpy as np


def max_pooling(img, G=8):
    H, W, C = img.shape

    nh = int(H/G)
    nw = int(W/G)

    for y in range(nh):
        for x in range(nw):
            for c in range(C):
                img[G*y:G*(y+1), G*x:G*(x+1), c] = np.max(img[G*y:G*(y+1), G*x:G*(x+1), c])
    return img

img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori.jpg")
img = max_pooling(img)
cv2.imwrite("out.jpg", img)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

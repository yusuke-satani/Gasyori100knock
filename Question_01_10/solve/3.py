import cv2
import numpy as np


def bgr2binary(img):
    b = img[:, :, 0]
    g = img[:, :, 1]
    r = img[:, :, 2]

    out = (0.2126 * r + 0.7152 * g + 0.0722 * b).astype(np.uint8)   #ここで単一チャンネルになってる
    return out


def binalization(img):
    img[img < 128] = 0
    print(img)
    print(img.shape)
    img[img >= 128] = 255
    return img

img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori.jpg")
img = bgr2binary(img)
img = binalization(img)
cv2.imwrite("out.jpg", img)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

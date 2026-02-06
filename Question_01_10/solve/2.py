import cv2
import numpy as np


def bgr2gray(img):
    print(img.shape)
    b = img[:, :, 0]
    g = img[:, :, 1]
    r = img[:, :, 2]

    print(r.shape)

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b   #ここで単一チャンネルになってる
    out = out.astype(np.uint8)
    print(out)
    print(out.shape) #(128,128,1)ではない

    return out


img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori.jpg")
img = bgr2gray(img)
cv2.imwrite("out.jpg", img)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

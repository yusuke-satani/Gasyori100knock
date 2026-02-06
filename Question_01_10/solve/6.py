import cv2
import numpy as np




def bgr2bgr4(img):
    b = img[:, :, 0]
    g = img[:, :, 1]
    r = img[:, :, 2]

    img[:, :, 0] = np.where(b < 64, 32,np.where(b < 128, 96,np.where(b < 192, 160,np.where(b < 256, 224, b))))
    img[:, :, 1] = np.where(g < 64, 32,np.where(g < 128, 96,np.where(g < 192, 160,np.where(g < 256, 224, b))))
    img[:, :, 2] = np.where(r < 64, 32,np.where(r < 128, 96,np.where(r < 192, 160,np.where(r < 256, 224, b))))

    return img


img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori.jpg")
img = bgr2bgr4(img)
cv2.imwrite("out.jpg", img)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

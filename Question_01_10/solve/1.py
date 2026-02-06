import cv2


def bgr2rgb(img):
    b = img[:, :, 0]
    g = img[:, :, 1]
    r = img[:, :, 2]

    img[:, :, 0] = r
    img[:, :, 1] = g
    img[:, :, 2] = b

    return img

img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori.jpg")
img = bgr2rgb(img)
cv2.imwrite("out.jpg", img)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

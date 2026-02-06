import cv2
import numpy as np

def bgr2gray(img):
    b = img[:, :, 0]
    g = img[:, :, 1]
    r = img[:, :, 2]

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b  
    out = out.astype(np.uint8)
	
    return out

def otsu_binary(out):
    max_sigma = 0    # imax_sigma → max_sigma
    max_t = 0
    
    for _t in range(1, 255):
        v0 = out[out < _t]           # np.whereより簡潔
        if len(v0) == 0: continue
        
        m0 = np.mean(v0)
        w0 = len(v0) / out.size      # 255 → out.size
        
        v1 = out[out >= _t]
        if len(v1) == 0: continue
        
        m1 = np.mean(v1)
        w1 = len(v1) / out.size      # w0 → w1 に修正
        
        sigma = w0 * w1 * ((m0 - m1) ** 2)
        if sigma > max_sigma:        # max_sigmaで比較
            max_sigma = sigma
            max_t = _t
            
    print("threshold >>", max_t)
    th = max_t
    out[out < th] = 0
    out[out >= th] = 255
    return out

img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori.jpg")
img = bgr2gray(img)
img = otsu_binary(img)
cv2.imwrite("out.jpg", img)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
		





    


import numpy as np
import cv2


def median_filtering(img, K_size=3):
    if len(img.shape)==3:
        H, W, C = img.shape
    else:
        img = np.expand_dims(img, axis=-1)
        H, W, C = img.shape

    pad = K_size // 2
    out = np.zeros((H+pad*2, W+pad*2, C), dtype=np.float32)
    print(out)
    out[pad:H+pad, pad:W+pad, :] = img.astype(np.float32)
    print("------------------------------------------------------------------")
    print(out)

    tmp = out.copy() 

    # filtering  #こっちは重複ありき
    for y in range(H):
        for x in range(W):
            for c in range(C):
                out[pad+y, pad+x, c] = np.median(tmp[y:y+K_size, x:x+K_size, c])
    print("------------------------------------------------------------------")
    print(out)
    #out = out[pad:pad+H, pad:pad+W].astype(np.uint8)  #
    out = out.astype(np.uint8)  #

    return out

# Read image
img = cv2.imread("/Users/yusuke.s/Documents/GitHub/Gasyori100knock/Question_01_10/imori_noise.jpg")
if img is None:
    print("Error: imori_noise.jpg not found!")
    exit()

# Gaussian Filter
out = median_filtering(img, K_size=3)

# Save result
cv2.imwrite("out.jpg", out)
cv2.imshow("result", out)
cv2.waitKey(0)
cv2.destroyAllWindows()


import cv2
import numpy as np


def harris_corner_detection(image, blockSize=2, ksize=3, k=0.04):
    # convert to grayscale if image isn't grayscale
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # make sure type is float32
    gray = np.float32(gray)

    dst = cv2.cornerHarris(gray, blockSize, ksize, k)

    # dilation helps in marking/showing corners
    dst = cv2.dilate(dst, None)
    print(type(dst), dst.max(), dst.min())

    # threshold for optimal value, mark corners in red
    image[dst > 0.03 * dst.max()] = [0, 0, 255]

    return

img = cv2.imread("example.png")

corner_image = harris_corner_detection(img, blockSize=3, ksize=5, k=0.01)

cv2.imshow("Harris Corners", corner_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

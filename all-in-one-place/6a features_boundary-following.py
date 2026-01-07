import cv2
import numpy as np


# RETR_EXTERNAL = retrieves extreme outer contours only
contours, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

first_contour = contours[0]
first_contour_swapped = np.array([y,x] for x,y in first_contour)  # OpenCV gives (x,y) but need (row,col)
print(first_contour_swapped)


# complete example
import matplotlib.pyplot as plt


coins = cv2.imread('coins.jpg')
coins_gray = cv2.cvtColor(coins, cv2.COLOR_BGR2GRAY)
_, coins_bw = cv2.threshold(coins_gray, 127, 255, cv2.THRESH_BINARY)

contours, _ = cv2.findContours(coins_bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
coin_boundary = contours[0]

plt.imshow(cv2.cvtColor(coins, cv2.COLOR_BGR2RGB))
plt.plot(coin_boundary[:,0,0], coin_boundary[:,0,1], 'r', linewidth=2)

plt.show()
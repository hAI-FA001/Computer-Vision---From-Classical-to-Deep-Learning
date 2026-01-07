import numpy as np
from skimage.io import imread
from skimage.filters import threshold_multiotsu, median
from skimage.color import rgb2gray
from skimage.morphology import square
from PIL import Image
import matplotlib.pyplot as plt


b_gray = imread('bottles.png')
# specify that we need 3 classes -> means 2 thresholds (2 thresh divides img into 3 parts)
thresholds = threshold_multiotsu(b_gray, classes=3)
print(thresholds)

bL = b_gray > thresholds[0]
bH = b_gray > thresholds[1]

# get liquid only
# bL = entire bottle, bH = unfilled part
# so subtracting gives liquid (filled part)
L = bL.astype(int) - bH.astype(int)

# 9x9 median filter
L1 = median(L, square(9))

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.ravel()

axes[0].imshow(b_gray)
axes[0].set_title("Bottles")
axes[0].axis('off')

axes[1].imshow(bL, cmap='gray')
axes[1].set_title("Liquid White")
axes[1].axis('off')

axes[2].imshow(bH, cmap='gray')
axes[2].set_title("Liquid Black")
axes[2].axis('off')

axes[3].imshow(L, cmap='gray')
axes[3].set_title("Liquid with noise")
axes[3].axis('off')

axes[4].imshow(L1, cmap='gray')
axes[4].set_title("Pure Liquid")
axes[4].axis('off')

plt.tight_layout()
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from skimage.measure import label, regionprops
from skimage.color import label2rgb


# labeling objects = label each connected compo, then show centroid of each connected compo


f = io.imread("objects.png")
# binarize the img using threshold, then label it
L, n = label(f > 0,return_num=True)

plt.imshow(f, cmap='gray')

# loop over each region's properties
for region in regionprops(L):
    # rbar -> row of centroid, cbar = col of centroid
    # can just call them r and c
    # ignore 3rd return value
    rbar, cbar, _ = region.centroid
    plt.plot(cbar, rbar, 'r*')

plt.show()
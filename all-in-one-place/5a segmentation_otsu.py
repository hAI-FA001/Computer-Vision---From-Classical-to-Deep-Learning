from skimage import io, filters, color


img = io.imread('example.png')
gray_img = color.rgb2gray(img)

thresh = filters.threshold_otsu(gray_img)

binary_img = gray_img > thresh



# complete example
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

I = Image.open("coins.png").convert('L')
I = np.array(I)

plt.figure(figsize=(10, 4))
plt.hist(I.ravel(), bins=256, range=(0, 255), fc='k', ec='k')
plt.title('Histogram')
plt.show()

level = filters.threshold_otsu(I)
print(f"Level = {level / 255}")

BW = I > level

plt.figure(figsize=(5, 5))
plt.imshow(BW, cmap='gray')
plt.title('Binary Image')
plt.show()

import numpy as np
from skimage import io, color
from scipy import stats


img_path = 'coins.jpg'
img = io.imread(img_path)
gray = color.rgb2gray(img)
px = gray.flatten()

mean = np.mean(px)
std = np.std(px)

skewness = stats.skew(px)
smoothness = 1 - (1 / (1 + std**2))

hist, _ = np.histogram(px, bins=256, range=(0,1), density=True)
uniformity = np.sum(hist**2)
entropy = -np.sum(hist * np.log2(hist +1e-9))

print(f"Mean: {mean}")
print(f"Std: {std}")
print(f"Skewness: {skewness}")
print(f"Smoothness: {smoothness}")
print(f"Uniformity: {uniformity}")
print(f"Entropy: {entropy}")

import numpy as np
from skimage import io, color, measure, morphology
from skimage.filters import threshold_otsu


img_path = 'bottles.tif'
img = io.imread(img_path)

gray_img = img  # assume input image is grayscale
thresh = threshold_otsu(gray_img)
bin_img = gray_img > thresh
label_img = measure.label(bin_img)

props = measure.regionprops(label_img)
largest_region = max(props, key=lambda x: x.area if x.label != 0 else 0)
largest_region_mask = label_img == largest_region.label

euler_num = measure.euler_number(largest_region_mask)
print(f"Euler Number of Largest Region: {euler_num}")

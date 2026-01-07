import cv2
from matplotlib import pyplot as plt
from PIL import Image


# read img
image_cv = cv2.imread("img.jpg")

# resize img
resized_img_cv = cv2.resize(image_cv, (800, 600))

# open a new figure window
plt.figure()

# create a subplot in 1st position of 1x2 grid
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(resized_img_cv, cv2.COLOR_BGR2GRAY))
plt.title("Resized img")



# display another img using PIL

img_pil = Image.open("other.jpg")
resized_img_pil = img_pil.resize((800, 600))

plt.subplot(1, 2, 2)
plt.imshow(resized_img_pil)
plt.title("Resized img with PIL")

plt.show()
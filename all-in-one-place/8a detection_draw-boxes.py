import numpy as np
import matplotlib.pyplot as plt


img = np.zeros((11,11))


# define (x1,y1), (x2,y2) of 2 objects

# (4,4) object
obj1_top_left = (3,3)
obj1_bottom_right = (7,7)  # (0+4-1, 0+4-1)

# (3,3) object
obj2_top_left = (6,6)
obj2_bottom_right = (8,8)  # (6+3-1, 6+3-1)


img[obj1_top_left[0]:obj1_bottom_right[0] +1, obj1_top_left[1]:obj1_bottom_right[1] +1] = 1
img[obj2_top_left[0]:obj2_bottom_right[0] +1, obj2_top_left[1]:obj2_bottom_right[1] +1] = 2

plt.figure(figsize=(5,5))
plt.imshow(img, cmap='hot', interpolation='nearest')
plt.colorbar()
plt.show()

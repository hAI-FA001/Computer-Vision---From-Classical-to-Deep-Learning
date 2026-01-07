import numpy as np
import matplotlib.pyplot as plt
from math import floor


def my_apply_filter(img, filter):
    height, width = img.shape
    dim = filter.shape[0]
    num_neighbor = floor(dim / 2)

    new_img = np.zeros_like(img)
    
    # print(num_neighbor)
    for x in range(num_neighbor, height - num_neighbor):
        for y in range(num_neighbor, width - num_neighbor):
            px = img[x-num_neighbor:x+num_neighbor +1, y-num_neighbor:y+num_neighbor +1]
            # print(px, px*filter)
            new_img[x, y] = (px * filter).sum()
    
    return new_img

def calc_harris_response(img, k):
    SOBEL_X = np.array([
        [1, 0, -1],
        [2, 0, -2],
        [1, 0, -1],
    ], dtype=np.float32)

    SOBEL_Y = np.array([
        [ 1,  2,  1],
        [ 0,  0,  0],
        [-1, -2, -1],
    ], dtype=np.float32)
    
    GAUSSIAN = np.array([
        [1, 2, 1],
        [2, 4, 2],
        [1, 2, 1],
    ], dtype=np.float32) / 16

    
    img = img.astype(np.float32)
    
    Ix = my_apply_filter(img, SOBEL_X)
    Iy = my_apply_filter(img, SOBEL_Y)

    # print(Ix, Iy)
    
    Ixx = Ix * Ix
    Iyy = Iy * Iy
    Ixy = Ix * Iy

    # print("AFTER PRODUCTS")
    # fig, ax = plt.subplots(3, 3)
    # ax[0, 0].imshow(Ixx)
    # ax[0, 1].imshow(Iyy)
    # ax[0, 2].imshow(Ixy)
    
    # print(Ixx)
    # print(Iyy)
    # print(Ixy)

    Ixx = my_apply_filter(Ixx, GAUSSIAN)
    Iyy = my_apply_filter(Iyy, GAUSSIAN)
    Ixy = my_apply_filter(Ixy, GAUSSIAN)

    # print("AFTER GAUSSIAN")
    # print(Ixx)
    # print(Iyy)
    # print(Ixy)
    
    
    # ax[1, 0].imshow(Ixx)
    # ax[1, 1].imshow(Iyy)
    # ax[1, 2].imshow(Ixy)
    
    
    harris_responses = np.zeros_like(img)
    # lambda1_values = np.zeros_like(img)
    # lambda2_values = np.zeros_like(img)
    
    for x in range(img.shape[0]):
        for y in range(img.shape[1]):
            M = np.array([
                [Ixx[x, y], Ixy[x, y]],
                [Ixy[x, y], Iyy[x, y]]
            ])

            lambda1 = M[0, 0]
            lambda2 = M[1, 1]

            det_M = lambda1 * lambda2 - M[1,0]*M[0,1]
            trace_M = lambda1 + lambda2
            harris_response = det_M - k*(trace_M**2)

            harris_responses[x, y] = harris_response
            # lambda1_values[x, y] = lambda1
            # lambda2_values[x, y] = lambda2

            # if x == 1 and y == 3:
            #     print(M)
            #     print(lambda1, lambda2)
            #     print(det_M, trace_M, harris_response)
    
    # print("AFTER VALUES")
    # ax[2, 0].imshow(harris_responses)
    # ax[2, 1].imshow(lambda1_values)
    # ax[2, 2].imshow(lambda2_values)
    
    # plt.show()

    return harris_responses


img = np.array([
    [ 10,  20,  30,  40,  50],
    [100, 100, 100, 100,  40],
    [100, 100, 100, 100,  30],
    [100, 100, 100, 100,  20],
    [100, 100, 100, 100,  10],
])


harris_responses = calc_harris_response(img, k=0.05)

edges = harris_responses.copy()
edges[edges >= 0] = 0
edges = np.abs(edges)

corners = harris_responses.copy()
corners[corners <= 0] = 0

flat_regions = harris_responses.copy()
flat_regions[flat_regions != 0] = -1


plt.imshow(img, cmap=plt.cm.gray)
plt.title("ORIGINAL IMAGE")
# plt.show()

fig, ax = plt.subplots(1, 3)
ax[0].imshow(edges, cmap=plt.cm.gray)
ax[0].set_title("EDGES")
ax[1].imshow(corners, cmap=plt.cm.gray)
ax[1].set_title("CORNERS")
ax[2].imshow(flat_regions, cmap=plt.cm.gray)
ax[2].set_title("FLAT REGIONS")
plt.show()

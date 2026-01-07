import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread
from skimage.transform import resize
from skimage.feature import hog
from skimage import exposure
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report


def sliding_window(img, step_sz, win_sz):
    for y in range(0, img.shape[0] - win_sz[1], step_sz):
        for x in range(0, img.shape[1] - win_sz[0], step_sz):
            yield (x, y, img[y:y + win_sz[1], x:x + win_sz[0]])

def detect_objects(img, clf, win_sz=(128,64), step_sz=32):
    scale = 0
    detections = []
    resized_img = img

    for (x,y,win) in sliding_window(resized_img, step_sz, win_sz):
        if win.shape[0] != win_sz[1] or win.shape[1] != win_sz[0]:
            continue

        features = hog(win, orientations=9, pixels_per_cell=(8,8), cells_per_block=(2,2), visualize=False, channel_axis=-1)
        features = features.reshape(1,-1)
        pred = clf.predict(features)
        if pred == 1:
            detections.append((x,y, clf.decision_function(features), scale))
    
        scale += 1

    return detections


test_img = imread('path/to/test_img.jpg')
detected_objs = detect_objects(test_img, clf)

f, ax = plt.subplots(figsize=(10,6))
ax.imshow(test_img)
for (x,y, _, scale) in detected_objs:
    rect = plt.Rectangle((x,y), 128, 64, linewidth=1, edgecolor='r', facecolor='none')
    ax.add_patch(rect)
plt.show()

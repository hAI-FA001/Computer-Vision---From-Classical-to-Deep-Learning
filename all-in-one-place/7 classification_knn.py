from skimage.feature import hog
from skimage.io import imread
from skimage.transform import resize

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report

import numpy as np
import glob


BASE_PATH = './dataaset'

fruit_imgs = []
fruit_labels = []

for fruit_type in ['apple', 'banana', 'orange']:
    for img_path in glob(f'{BASE_PATH}/{fruit_type}/*.jpg'):
        img = imread(img_path)
        img = resize(img, (128,64))

        fruit_imgs.append(img)
        fruit_labels.append(fruit_type)

hog_features = [hog(img, pixels_per_cell=(8,8), cells_per_block=(2,2), visualize=False) for img in fruit_imgs]

hog_features = np.array(hog_features)
labels = np.array(fruit_labels)

X_tr, X_ts, y_tr, y_ts = train_test_split(hog_features, labels, test_size=0.2, random_state=42)
clf = KNeighborsClassifier(n_neighbors=5)

clf.fit(X_tr, y_tr)

y_pred = clf.predict(X_ts)
print(classification_report(y_ts, y_pred))

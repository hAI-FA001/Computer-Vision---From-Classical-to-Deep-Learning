import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread
from skimage.transform import resize
from skimage.feature import hog
from skimage import exposure
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report


def load_imgs(img_files):
    return [resize(imread(file), (128,64)) for file in img_files]

def extract_features(imgs):
    return [hog(img, orientations=9, pixels_per_cell=(8,8), cells_per_block=(2,2), visualize=False, channel_axis=-1) for img in imgs]


# example paths
pos_imgs = load_imgs(['path/to/pos1.jpg', 'path/to/pos2.jpg', ...])
neg_imgs = load_imgs(['path/to/neg1.jpg', 'path/to/neg2.jpg', ...])

pos_features = extract_features(pos_imgs)
neg_features = extract_features(neg_imgs)

# e.g. [1]*4 + [0]*3 ->  [1,1,1,1] + [0,0,0] -> [1,1,1,1,0,0,0]
labels = np.array([1]*len(pos_features) + [0]*len(neg_features))
features = np.array(pos_features + neg_features)

X_tr, X_ts, y_tr, y_ts = train_test_split(features, labels, test_size=0.2, random_state=42)

clf = LinearSVC()
clf.fit(X_tr, y_tr)
y_pred = clf.predict(X_ts)

print('Classification Report:\n', classification_report(y_ts, y_pred))


def detect_obj(img, clf, thresh=0.5):
    img_resized = resize(img, (128,64))
    features = hog(img_resized, orientations=9, pixels_per_cell=(8,8), cells_per_block=(2,2), visualize=False, channel_axis=-1)
    pred = clf.decision_function([features])

    if pred > thresh:
        return 'Object Detected'
    else:
        return 'No object detected'

# example path
test_img = imread('path/to/test_img.jpg')
print(detect_obj(test_img))

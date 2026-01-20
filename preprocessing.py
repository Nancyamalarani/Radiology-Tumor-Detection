import os
import cv2
import numpy as np

def load_data(data_dir):
    X = []
    y = []

    for label, folder in enumerate(["no", "yes"]):
        folder_path = os.path.join(data_dir, folder)
        for img_name in os.listdir(folder_path):
            img_path = os.path.join(folder_path, img_name)
            img = cv2.imread(img_path)
            if img is None:
                continue
            img = cv2.resize(img, (128, 128))
            X.append(img)
            y.append(label)

    X = np.array(X)
    y = np.array(y)
    return X, y
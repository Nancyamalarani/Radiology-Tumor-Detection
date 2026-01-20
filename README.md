# Radiology Tumor Detection

This project is about detecting brain tumors from MRI images using deep learning.
It was done as a learning project related to radiology and biomedical engineering.

The model classifies MRI images into:
- Tumor present
- No tumor

---

## About the Project

Brain tumor detection is an important task in medical imaging and radiology.
In this project, a Convolutional Neural Network (CNN) is trained on MRI images
to automatically detect whether a tumor is present or not.

This project helped me understand:
- Medical image preprocessing
- CNN model building
- Training and evaluation of models
- Basic workflow of a machine learning project

---

## Folder Structure

Radiology-Tumor-Detection/
- data/  
  - yes/   (MRI images with tumor)
  - no/    (MRI images without tumor)
- preprocessing.py   (loads and preprocesses images)
- model.py           (CNN model definition)
- train.py           (training the model)
- evaluate.py        (evaluating the model)
- requirements.txt   (required libraries)
- .gitignore
- README.md

---

## Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- NumPy
- Scikit-learn

---

## Dataset

The dataset consists of brain MRI images including:
- Glioma tumors
- Meningioma tumors
- Pituitary tumors
- Healthy brain images

The dataset is not included in this repository due to its large size.

---

## How to Run the Project

1. Install the required libraries:
pip install -r requirements.txt
2. Train the model:
python train.py
3. Evaluate the model:
python evaluate.py

---

## Results

The trained model achieved very good performance on the test data.
Evaluation metrics such as accuracy, precision, recall, and F1-score were high,
showing that the model is able to classify MRI images correctly.

---

## Purpose

This project is created for:
- Academic learning
- Biomedical engineering practice
- Understanding radiology image analysis
- Building a basic medical AI project

---

## Author

Biomedical Engineering Student  
Interested in radiology, medical imaging, and machine learning
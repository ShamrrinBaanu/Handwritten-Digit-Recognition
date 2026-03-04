# 🧠 Handwritten Digit Recognition System

A Deep Learning project that recognizes handwritten digits (0–9) 
using a Convolutional Neural Network (CNN) trained on the MNIST dataset.

Users can draw digits using the mouse, and the model predicts the digit in real-time.

---

## 🚀 Features

- CNN trained on MNIST dataset
- Real-time digit prediction
- Drawing interface using OpenCV
- Model saved as mnist_model.h5
- ~98% test accuracy

---

## 📂 Project Structure

DigitRecognizer/
│── train_model.py      # Train CNN model
│── draw_digit.py       # Draw and predict digits
│── mnist_model.h5      # Saved trained model
│── README.md

---

## 🛠 Technologies Used

- Python
- TensorFlow / Keras
- NumPy
- OpenCV

---

## 🧠 Model Architecture

- Conv2D (32 filters, 3x3) + ReLU
- MaxPooling2D
- Conv2D (64 filters, 3x3) + ReLU
- MaxPooling2D
- Flatten
- Dense (128 neurons) + ReLU
- Output Layer (10 neurons) + Softmax

Optimizer: Adam  
Loss Function: Sparse Categorical Crossentropy  

---

## 📊 Dataset

- Dataset: MNIST
- Image size: 28x28 grayscale
- Classes: 10 (digits 0–9)

---

## ▶️ How to Run

### 1. Install required libraries

pip install tensorflow numpy opencv-python

### 2. Train the model

python train_model.py

### 3. Run the drawing application

python draw_digit.py

---

## 🎮 Controls

- Draw using mouse
- Press S → Predict digit
- Press C → Clear screen
- Press ESC → Exit

---

## 🔮 Future Improvements

- Convert to web app
- Deploy online
- Add probability confidence display
- Improve preprocessing

---

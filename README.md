# 🚗 Real-Time Driver Drowsiness Detection Using Deep Learning

This project implements a **real-time driver drowsiness detection system** using **Convolutional Neural Networks (CNNs)** and **OpenCV**.  
The system monitors a driver's facial features (eye closure, yawning, and head movement) to predict fatigue and trigger alerts to prevent accidents.

---

## 🧠 Overview
Drowsy driving is one of the leading causes of road accidents worldwide.  
This project leverages **computer vision and deep learning** to detect early signs of driver fatigue in real-time.

### Key Features
- Real-time video stream analysis using **OpenCV**
- Deep CNN model trained to classify “Drowsy” vs “Alert” states
- Automatic alert system with sound notification
- Works on both live webcam feed and pre-recorded videos
- Compatible with GPU and CPU environments

---

## 🏗️ System Workflow
1. **Frame Capture** – Webcam captures continuous video frames  
2. **Face & Eye Detection** – Detected using Haar Cascade classifiers  
3. **Preprocessing** – Grayscale conversion, resizing, normalization  
4. **Model Prediction** – CNN predicts driver state  
5. **Alert Trigger** – Audio alert when drowsiness is detected consecutively  

**Fig. 1: Workflow of the Proposed System**
![Workflow](fig1_workflow.png)

---

## ⚙️ Technologies Used
- **Python 3.10+**
- **TensorFlow / Keras**
- **OpenCV**
- **NumPy, Matplotlib**
- **winsound (for alert tone on Windows)**

---

## 📁 Project Structure

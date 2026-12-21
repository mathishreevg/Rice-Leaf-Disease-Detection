# 🌾 Rice Leaf Disease Detection Using Deep Learning

An AI-powered web application that detects rice leaf diseases using a trained MobileNetV2 deep learning model and Streamlit.

## 🚀 Project Overview

This project identifies three common rice leaf diseases by analyzing uploaded leaf images and predicting the most likely disease with a confidence score.

## 🎯 Supported Diseases

- Bacterial Leaf Blight
- Brown Spot
- Leaf Smut

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- MobileNetV2
- Streamlit
- NumPy
- Pillow

## 🧠 Model Architecture

- Deep Learning Model: MobileNetV2
- Input Image Size: 224 × 224 × 3
- Output: 3 Disease Classes
- Prediction: Class-wise Probability Scores

## ⚙️ Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/mathishreevg/Rice-Leaf-Disease-Detection.git
```

2. Navigate to the project directory:

```bash
cd Rice-Leaf-Disease-Detection
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## 🌐 Live Demo

[Open RiceLeaf AI Disease Detection](https://rice-leaf-ai-2026.streamlit.app/)

## 📂 Project Structure

```text
Rice-Leaf-Disease-Detection/
│
├── app.py
├── requirements.txt
├── class_names.json
├── MobileNetV2_Rice_Leaf_Disease.keras
└── README.md
```

## ⚠️ Disclaimer

This application is an educational AI-based image classification prototype. Predictions should be verified by qualified agricultural experts before making crop treatment decisions.

## 👨‍💻 Author

Mathishreevg


## Application Screenshots

### Home Page
![Home Page](homepage.png)

### Bacterial Leaf Blight Prediction
![Bacterial Leaf Blight](<bacterial Blight disease prediction.png>)

### Leaf Smut Prediction
![Leaf Smut](<Leaf_smut prediction.png>)

### Brown Spot Prediction
![Brown Spot](<Brown spot prediction.png>)




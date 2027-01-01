# Breast Cancer Classification Using Machine Learning
## Live Demo 
https://breast-cancer-classification-bbh5ivchpgfygtdddmahup.streamlit.app/


## Project Overview

This project focuses on developing a machine learning pipeline for breast cancer classification using the Wisconsin Diagnostic Breast Cancer dataset.

The main objective is to build and evaluate classification models capable of distinguishing between benign and malignant breast tumors based on diagnostic features.

The project demonstrates an end-to-end machine learning workflow, including data preprocessing, exploratory data analysis, model training, evaluation, optimization, and model saving.

---

## Dataset

**Dataset:** Wisconsin Diagnostic Breast Cancer Dataset (WDBC)

The dataset contains measurements computed from digitized images of fine needle aspirate (FNA) of breast masses.

### Dataset Information

- Number of samples: 569
- Number of features: 30
- Target variable:
  - Benign (B)
  - Malignant (M)

---

## Project Workflow

The following steps were performed:

1. Data Loading
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Scaling
5. Model Training
6. Model Evaluation
7. Model Comparison
8. ROC-AUC Analysis
9. Cross Validation
10. Hyperparameter Optimization
11. Final Model Selection
12. Model Saving

---

## Machine Learning Models

The following classification algorithms were implemented:

- Logistic Regression
- Random Forest
- Decision Tree
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)
- Gradient Boosting
- XGBoost

---

## Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC Curve
- AUC Score
- Stratified Cross Validation

---

## Final Model

After evaluation and hyperparameter tuning, Support Vector Machine (SVM) was selected as the final model.

Performance:

- Test Accuracy: 97.37%
- Cross Validation Accuracy: 97.58%
- Malignant Recall: 0.93 (39/42)
- Malignant Precision: 1.00

The trained model was saved as:

```
models/final_svm_model.pkl
```

---

## Results Visualization

The project includes:

- Diagnosis distribution analysis
- Correlation heatmap
- Confusion matrices
- ROC-AUC comparison
- Feature importance analysis

---

## Project Structure

```
Breast_Cancer_Project/

│
├── data/
│   └── dataset files
│
├── images/
│   ├── correlation_heatmap.png
│   ├── confusion_matrix_*.png
│   ├── roc_curve_comparison.png
│   ├── feature_importance.png
│
├── models/
│   └── final_svm_model.pkl
│
├── results/
│   ├── model_comparison.csv
│   ├── auc_comparison.csv
│   ├── cross_validation_results.csv
│   └── feature_importance.csv
│
├── breast_cancer_prediction.ipynb
│
└── README.md
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## Author

Fatemeh Abedi

PhD Student in Artificial Intelligence

Research Interest:
Healthcare Data Science and Medical AI

## Visualizations
<img src="images/model_accuracy_comparison.png" width="700">
<img src="images/feature_importance.png" width="700">
<img src="images/roc_curve_comparison.png" width="700">

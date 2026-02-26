#  House Price Prediction (ML Project)

This project predicts **house prices** using machine learning based on housing features like income, location, and population. It follows a clean **end-to-end ML pipeline** approach.

---

##  Overview

* **Problem:** Regression
* **Target:** `median_house_value`
* **Model:** RandomForest Regressor
* **Tools:** Python, Pandas, Scikit-learn,numpy

---

##  Workflow

1. Load housing dataset
2. Stratified train-test split (using income category)
3. Data preprocessing with pipelines

   * Missing value handling
   * Scaling & One-Hot Encoding
4. Model training & evaluation
5. Save model and pipeline using `joblib`

---

## Files

```
model.pkl      # Trained model
pipeline.pkl   # Preprocessing pipeline
```

---

##  Evaluation Metrics

* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

---

##  Run Project

```bash
pip install -r requirements.txt
python train.py
```

---

##  Author

**Yogesh Vatukiya**

---

If you find this project useful, give it a star on GitHub!

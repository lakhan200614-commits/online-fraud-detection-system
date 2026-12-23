# 💳 FraudScope | Online Fraud Detection System

A machine learning project that detects potentially fraudulent transactions using **Logistic Regression** and an interactive **Streamlit** application. Enter transaction details to receive a fraud prediction and an estimated fraud probability.

![FraudScope transaction analyzer showing an example low-risk transaction](docs/images/fraudscope-analyzer.jpg)

*FraudScope web interface, shown with example transaction values. The repository also contains a standalone Streamlit app that can be run locally.*

## Project highlights

| | Result |
|---|---|
| Machine learning algorithm | Logistic Regression |
| Dataset | 10,000 synthetic transactions |
| Model inputs | 17 numerical and categorical features |
| Evaluation | Stratified 80/20 train-test split |
| Test accuracy | **79.9%** |
| Precision, recall and F1-score (fraud class) | **79.9% each** |

> **Educational project:** The model is trained and evaluated on balanced synthetic data, not bank transaction records. These results do not establish real-world fraud detection performance.

## Features

- Predict whether a transaction is flagged as fraudulent or not fraudulent.
- Display the estimated probability of fraud.
- Enter transaction amount, payment method, account balance, device type, location, merchant category, and other risk signals.
- Preprocess numerical and categorical features using a saved preprocessing pipeline.
- Reproduce the training and evaluation in a Jupyter notebook.
- Explore the hosted FraudScope interface, which also includes example transactions, risk factors, history and dark mode.

## Technology stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine learning | scikit-learn |
| Model persistence | Joblib |
| Local web application | Streamlit |
| Development | Jupyter Notebook |

## How it works

```mermaid
flowchart LR
    A["Synthetic transaction dataset"] --> B["Data exploration and feature selection"]
    B --> C["Stratified train/test split"]
    C --> D["One-hot encoding and standard scaling"]
    D --> E["Logistic regression"]
    E --> F["Model evaluation"]
    E --> G["Saved model and preprocessor"]
    G --> H["Streamlit prediction app"]
```

1. Load and explore the dataset, check for missing values, and inspect the target distribution.
2. Remove transaction ID, user ID and timestamp from the model inputs.
3. Split the data into 8,000 training rows and 2,000 held-out test rows, preserving class balance.
4. Fit the preprocessing pipeline on the training data only. One-hot encode categorical features and standardize numerical features.
5. Train logistic regression, evaluate it on the test set, and save the trained model and preprocessor.
6. Use the saved files to transform transaction inputs and generate predictions in the local app.

## Dataset

The dataset is supplied in [synthetic_fraud_dataset_balanced_10000.csv](synthetic_fraud_dataset_balanced_10000.csv).

- **10,000** transactions and 21 original columns, including the target label.
- **5,000** fraudulent samples and **5,000** legitimate samples.
- **17** features used for prediction; identifiers and timestamp are excluded.
- Target: `Fraud_Label` (0 = legitimate, 1 = fraud).

<img src="docs/images/fraud-distribution.png" alt="Dataset class distribution: 5,000 legitimate and 5,000 fraud examples" width="540">

## Model evaluation

The model correctly classified **1,598 of 2,000** held-out synthetic transactions. The test set contains equal numbers of legitimate and fraudulent samples.

| Metric | Score |
|---|---:|
| Accuracy | **79.9%** |
| Fraud precision | 79.9% |
| Fraud recall | 79.9% |
| Fraud F1-score | 79.9% |
| Majority-class baseline | 50.0% |

### Confusion matrix

| Actual / predicted | Legitimate (0) | Fraud (1) |
|---|---:|---:|
| Legitimate (0) | 799 TN | 201 FP |
| Fraud (1) | 201 FN | 799 TP |

<img src="docs/images/confusion-matrix.png" alt="Confusion matrix with 799 true negatives, 201 false positives, 201 false negatives and 799 true positives" width="540">

The model identified 799 of 1,000 simulated fraud cases, missed 201, and incorrectly flagged 201 of 1,000 legitimate cases. See [the training notebook](np.ipynb) for the original evaluation and plots.

## Run locally

Python 3.13 was used in the training notebook. Open a terminal or PowerShell in your preferred working folder.

**1. Clone the repository**

```bash
git clone https://github.com/lakhan200614-commits/online-fraud-detection-system.git
cd online-fraud-detection-system
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

**3. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Start the app**

```bash
python -m streamlit run app.py
```

Streamlit will provide a local URL. Enter example transaction details and select **Check Transaction** to see the prediction.

Run these commands from the repository directory so that the app can find `fraud_model.pkl` and `preprocessor.pkl`.

### Retrain the model

The repository includes the trained model and preprocessing files so retraining is optional. To reproduce the results:

```bash
python -m pip install notebook
python -m jupyter notebook np.ipynb
```

Choose **Run All** in the notebook. It recreates both model files. If a library version mismatch prevents loading the supplied files, retrain the model with your installed dependencies.

## Project structure

```text
online-fraud-detection-system/
├── app.py                                   # Streamlit prediction interface
├── np.ipynb                                 # Data exploration, training and evaluation
├── synthetic_fraud_dataset_balanced_10000.csv # Synthetic dataset
├── fraud_model.pkl                          # Trained logistic regression model
├── preprocessor.pkl                         # Fitted encoder and scaler
├── requirements.txt                         # Python dependencies
├── docs/images/                             # App screenshot and notebook figures
└── README.md                                # Project documentation
```

## Limitations and future improvements

- Synthetic, balanced data does not represent the frequency or diversity of actual fraud.
- False positives and false negatives remain; predictions should not be used to make financial decisions.
- Future work could evaluate additional classifiers, analyze precision-recall curves, and validate the model on suitable real-world datasets.

## Author

[lakhan200614-commits](https://github.com/lakhan200614-commits)

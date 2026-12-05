# 💳 Online Fraud Detection System

Machine learning project that predicts whether a transaction is fraud, using Logistic Regression and a Streamlit web app.

## Files
| File | Work |
|---|---|
| `np.ipynb` | Data analysis, model training, saving the model |
| `app.py` | Streamlit web app |
| `synthetic_fraud_dataset_balanced_10000.csv` | Dataset (10,000 synthetic transactions) |
| `fraud_model.pkl` | Trained model |
| `preprocessor.pkl` | Encoder and scaler |
| `requirements.txt` | Required libraries |

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
To train again, open `np.ipynb` and click **Run All**.

## Result
Logistic Regression test accuracy: about 80% (80/20 split). The data is synthetic, so this does not reflect real-world performance.

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans


# ================= EXPENSE FORECAST =================
def predict_future_expense(df):
    if df.empty or len(df) < 10:
        return None

    df = df.copy()
    df = df.sort_values("date")

    # Feature engineering
    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["weekday"] = df["date"].dt.weekday

    # Encode category
    df = pd.get_dummies(df, columns=["category"], drop_first=True)

    features = ["day", "month", "weekday"] + [
        col for col in df.columns if "category_" in col
    ]

    X = df[features]
    y = df["amount"]

    model = LinearRegression()
    model.fit(X, y)

    # Predict for the next day
    last_date = df["date"].max()
    future = pd.DataFrame({
        "day": [last_date.day],
        "month": [last_date.month],
        "weekday": [(last_date.weekday() + 1) % 7]
    })

    # Match the training columns
    for col in X.columns:
        if col not in future.columns:
            future[col] = 0

    future = future[X.columns]
    prediction = model.predict(future)

    return round(prediction[0], 2)


# ================= CLUSTERING =================
def spending_clusters(df):
    if df.empty or len(df) < 10:
        return None

    df = df.copy()
    df["day"] = df["date"].dt.day

    X = df[["amount", "day"]]

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df["cluster"] = kmeans.fit_predict(X)

    return df[["amount", "day", "cluster"]]


# ================= ANOMALY DETECTION =================
def detect_anomalies(df):
    if df.empty:
        return pd.DataFrame()

    q1 = df["amount"].quantile(0.25)
    q3 = df["amount"].quantile(0.75)
    iqr = q3 - q1

    threshold = q3 + 1.5 * iqr
    return df[df["amount"] > threshold]

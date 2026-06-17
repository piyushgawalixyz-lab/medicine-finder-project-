import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

df = pd.read_csv("medicine_stock.csv")

X = df[["Demand"]]
y = df["Stock"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "medicine_model.pkl")

print("Model Saved Successfully")
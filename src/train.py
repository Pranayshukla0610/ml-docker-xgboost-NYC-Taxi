import xgboost as xgb
import joblib
import os

def train_model(X_train, y_train):
    model = xgb.XGBRegressor(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8
    )

    model.fit(X_train, y_train)

    if not os.path.exists("models"):
        os.makedirs("models")

    joblib.dump(model, "models/xgboost_model.pkl")

    print("Model trained & saved!")

    return model
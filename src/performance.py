from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import logging

def evaluate_model(y_true, y_pred, model_name="Model"):
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)
    logging.info(f"{model_name} - RMSE: {rmse:.2f}, R2: {r2:.2f}")
    return {"rmse": rmse, "r2": r2}
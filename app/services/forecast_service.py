import numpy as np
from sklearn.linear_model import LinearRegression
import datetime

class ForecastService:
    def __init__(self):
        # Mock historical price data (last 10 months)
        self.history_x = np.array(range(10)).reshape(-1, 1)
        self.history_y = np.array([500, 510, 505, 520, 530, 540, 535, 550, 560, 570])

    def predict_next_month(self) -> dict:
        """
        Predicts next month's price using linear regression.
        """
        model = LinearRegression()
        model.fit(self.history_x, self.history_y)
        
        next_month = np.array([[10]])
        prediction = model.predict(next_month)[0]
        
        return {
            "predicted_price": round(float(prediction), 2),
            "confidence": "Medium (Linear Regression)",
            "trend": "Upward" if prediction > self.history_y[-1] else "Downward"
        }

forecast_service = ForecastService()

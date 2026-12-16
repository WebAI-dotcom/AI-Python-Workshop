import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

def train_model():
    # داده تمرینی ساختگی: ساعت مطالعه و امتیاز فرضی
    rng = np.random.default_rng(7)
    hours = np.linspace(0, 10, 60)
    scores = 25 + 6 * hours + rng.normal(0, 5, size=len(hours))
    X = hours.reshape(-1, 1)
    X_train, X_test, y_train, y_test = train_test_split(X, scores, test_size=0.25, random_state=7)
    model = LinearRegression().fit(X_train, y_train)
    return model, mean_absolute_error(y_test, model.predict(X_test))

import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# --- 1. Custom Linear Regression Model ---

class CustomLinearRegression:
    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.learning_rate = learning_rate
        self.n_iterations = n_iterations
        self.weights = None
        self.bias = None

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0

        # Gradient Descent
        for _ in range(self.n_iterations):
            y_pred = self.predict(X)

            # Calculate gradients
            dw = (1 / n_samples) * np.dot(X.T, (y_pred - y))
            db = (1 / n_samples) * np.sum(y_pred - y)

            # Update weights and bias
            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db
    
    def predict(self, X):
        return np.dot(X, self.weights) + self.bias

# --- 2. Data Generation and Preprocessing ---

# Generate some random data
np.random.seed(42)
X = np.random.rand(100, 1) * 10
y = 2 * X + 1 + np.random.randn(100, 1) * 2  # y = 2x + 1 with some noise

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Reshape y to 1D arrays for easier handling by metrics
y_train = y_train.flatten()
y_test = y_test.flatten()

# --- 3. Training and Evaluation ---

# --- Custom Model ---
custom_model = CustomLinearRegression(learning_rate=0.01, n_iterations=1000)
custom_model.fit(X_train, y_train)
custom_y_pred = custom_model.predict(X_test)

# --- Scikit-learn Model ---
sklearn_model = LinearRegression()
sklearn_model.fit(X_train, y_train)
sklearn_y_pred = sklearn_model.predict(X_test)

# --- 4. Performance Metrics ---

def calculate_metrics(y_true, y_pred):
    mse = mean_squared_error(y_true, y_pred)
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    return mse, mae, r2

custom_mse, custom_mae, custom_r2 = calculate_metrics(y_test, custom_y_pred)
sklearn_mse, sklearn_mae, sklearn_r2 = calculate_metrics(y_test, sklearn_y_pred)

print("--- Performance Metrics ---")
print("Custom Model:")
print(f"  MSE: {custom_mse:.4f}")
print(f"  MAE: {custom_mae:.4f}")
print(f"  R²: {custom_r2:.4f}")
print("\nScikit-learn Model:")
print(f"  MSE: {sklearn_mse:.4f}")
print(f"  MAE: {sklearn_mae:.4f}")
print(f"  R²: {sklearn_r2:.4f}")

# --- 5. Visualization ---

plt.figure(figsize=(10, 6))

# Plot the data points
plt.scatter(X_test, y_test, color='blue', label='Actual Data Points')

# Plot the best-fit line from the custom model
plt.plot(X_test, custom_y_pred, color='red', linewidth=2, label=f'Custom Model Line (w={custom_model.weights[0]:.2f}, b={custom_model.bias:.2f})')

# Plot the best-fit line from the scikit-learn model
plt.plot(X_test, sklearn_y_pred, color='green', linewidth=2, linestyle='--', label=f'Scikit-learn Model Line (w={sklearn_model.coef_[0]:.2f}, b={sklearn_model.intercept_:.2f})')

plt.title('Linear Regression: Custom vs Scikit-learn')
plt.xlabel('Feature (X)')
plt.ylabel('Target (y)')
plt.legend()
plt.grid(True)
plt.show()
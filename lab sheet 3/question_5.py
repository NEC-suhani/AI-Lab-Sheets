import numpy as np

class SimpleSVM:
    def __init__(self, lr=0.001, lambda_param=0.01, n_iters=1000):
        self.lr = lr
        self.lambda_param = lambda_param
        self.n_iters = n_iters
        self.w = None
        self.b = None

    def fit(self, X, y):
        n_samples, n_features = X.shape
        y_ = np.where(y <= 0, -1, 1)
        
        self.w = np.zeros(n_features)
        self.b = 0

        for _ in range(self.n_iters):
            for idx, x_i in enumerate(X):
                condition = y_[idx] * (np.dot(x_i, self.w) - self.b) >= 1
                if condition:
                    self.w -= self.lr * (2 * self.lambda_param * self.w)
                else:
                    self.w -= self.lr * (2 * self.lambda_param * self.w - np.dot(x_i, y_[idx]))
                    self.b -= self.lr * y_[idx]

    def predict(self, X):
        approx = np.dot(X, self.w) - self.b
        return np.sign(approx)

if __name__ == "__main__":
    X = np.array([[1, 2], [2, 3], [3, 3], [6, 6], [7, 7], [8, 8]])
    y = np.array([-1, -1, -1, 1, 1, 1])
    
    svm = SimpleSVM()
    svm.fit(X, y)
    
    test_pts = np.array([[2, 2], [10, 10]])
    preds = svm.predict(test_pts)
    
    print("SVM Results:")
    for pt, p in zip(test_pts, preds):
        print(f"Point: {pt}, Predicted Class: {p}")

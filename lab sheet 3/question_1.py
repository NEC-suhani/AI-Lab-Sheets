import numpy as np

class Perceptron:
    def __init__(self, input_size, learning_rate=0.1, epochs=100):
        self.weights = np.zeros(input_size + 1)
        self.lr = learning_rate
        self.epochs = epochs

    def activation(self, x):
        return 1 if x >= 0 else 0

    def predict(self, x):
        x = np.insert(x, 0, 1) # Add bias
        z = self.weights.T.dot(x)
        return self.activation(z)

    def train(self, X, y):
        for _ in range(self.epochs):
            for i in range(X.shape[0]):
                y_pred = self.predict(X[i])
                error = y[i] - y_pred
                self.weights += self.lr * error * np.insert(X[i], 0, 1)

if __name__ == "__main__":
    X = np.array([[0,0], [0,1], [1,0], [1,1]])
    y = np.array([0, 0, 0, 1])
    
    p = Perceptron(input_size=2)
    p.train(X, y)
    
    print("AND Gate Perceptron Results:")
    for x in X:
        print(f"Input: {x}, Predicted: {p.predict(x)}")

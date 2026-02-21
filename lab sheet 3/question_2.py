import numpy as np

class MultiLayerPerceptron:
    def __init__(self, input_size, hidden_size, output_size, lr=0.1):
        self.w1 = np.random.randn(input_size, hidden_size)
        self.w2 = np.random.randn(hidden_size, output_size)
        self.lr = lr

    def sigmoid(self, x): return 1 / (1 + np.exp(-x))
    def sigmoid_derivative(self, x): return x * (1 - x)

    def forward(self, X):
        self.z2 = np.dot(X, self.w1)
        self.a2 = self.sigmoid(self.z2)
        self.z3 = np.dot(self.a2, self.w2)
        self.a3 = self.sigmoid(self.z3)
        return self.a3

    def backward(self, X, y, output):
        output_error = y - output
        output_delta = output_error * self.sigmoid_derivative(output)
        
        z2_error = output_delta.dot(self.w2.T)
        z2_delta = z2_error * self.sigmoid_derivative(self.a2)
        
        self.w2 += self.a2.T.dot(output_delta) * self.lr
        self.w1 += X.T.dot(z2_delta) * self.lr

    def train(self, X, y, epochs=10000):
        for _ in range(epochs):
            output = self.forward(X)
            self.backward(X, y, output)

if __name__ == "__main__":
    X = np.array([[0,0], [0,1], [1,0], [1,1]])
    y = np.array([[0], [1], [1], [0]]) # XOR
    
    mlp = MultiLayerPerceptron(2, 4, 1)
    mlp.train(X, y)
    
    print("XOR Gate MLP Results:")
    for x in X:
        pred = mlp.forward(x.reshape(1, -1))
        print(f"Input: {x}, Predicted: {round(pred[0][0])} (Actual: {pred[0][0]:.4f})")

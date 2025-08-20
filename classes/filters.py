import numpy as np

# DO NOT USE NUMPY VECTORIZATION FOR IMPLEMENTING FILTER DIFFERENCE EQUATIONS

class Filter:
    @staticmethod
    def feedforward1(x: np.ndarray, a0, a1):
        y = np.zeros_like(x)

        y[0] = a0 * x[0]

        for n in range(1, x.shape[0]):
            y[n] = a0 * x[n] + a1 * x[n - 1]

        return y

    @staticmethod
    def feedback1(x: np.ndarray, a0, b1):
        y = np.zeros_like(x)

        y[0] = a0 * x[0]

        for n in range(1, x.shape[0]):
            y[n] = a0 * x[n] - b1 * y[n - 1]

        return y

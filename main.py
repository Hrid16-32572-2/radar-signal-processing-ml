# Radar signal processing prototype
import numpy as np

def process_signal(data):
    return np.mean(data)

if __name__ == "__main__":
    sample = np.random.randn(100)
    print("Processed signal:", process_signal(sample))

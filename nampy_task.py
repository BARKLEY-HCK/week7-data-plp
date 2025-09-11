import numpy as np

def numpy_demo():
    # Create numpy array
    arr = np.arange(1, 11)  # numbers 1 to 10
    print("The Numpy Array:", arr)

    # Perform basic operations
    print("Sum:", np.sum(arr))
    print("Mean:", np.mean(arr))
    print("Standard Deviation:", np.std(arr))
    print("Squared:", np.square(arr))

if __name__ == "__main__":
    numpy_demo()

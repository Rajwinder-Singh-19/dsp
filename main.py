from classes.signal_generators import *
import matplotlib.pyplot as plt
import sounddevice as sd


def main():
    sig = Event(0.002, 0.0001, 0).step().feedback_filter1(0.5, -0.5)
    plt.stem(sig.time, sig.sample_buffer)
    plt.show()


if __name__ == "__main__":
    main()

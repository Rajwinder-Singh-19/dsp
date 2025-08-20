__all__ = ["Signal", "Oscillator", "Event"]
import numpy as np
import sounddevice as sd
from classes.filters import Filter
from classes.waveforms import Periodic, NonPeriodic


class Signal:
    sample_rate_Hz = 48000

    def __init__(self, duration_sec, volume_dB):
        self.duration_sec = duration_sec
        self.volume_dB = volume_dB
        self.num_samples = int(np.ceil(duration_sec * Signal.sample_rate_Hz))
        self.sample_buffer = np.zeros(self.num_samples)
        self.time = np.arange(self.num_samples) / Signal.sample_rate_Hz

    def feedforward_filter1(self, a0, a1):
        self.sample_buffer = Filter.feedforward1(self.sample_buffer, a0, a1)
        return self

    def feedback_filter1(self, a0, b1):
        self.sample_buffer = Filter.feedback1(self.sample_buffer, a0, b1)
        return self

    def play(self):
        sd.play(self.sample_buffer, Signal.sample_rate_Hz)
        sd.wait()
        return self

    def spectrum(self):
        eps = np.finfo(float).eps
        spectrum = np.fft.rfft(self.sample_buffer)
        mag = np.abs(spectrum) / self.num_samples

        if self.num_samples % 2 == 0:
            mag[1:-1] *= 2
        else:
            mag[1:] *= 2

        spectrum_dB = 20 * np.log10(mag + eps)
        freqs_Hz = np.fft.rfftfreq(self.num_samples, 1 / Signal.sample_rate_Hz)
        return freqs_Hz, spectrum_dB


class Oscillator(Signal):
    def __init__(self, frequency_Hz, phase_deg, duration_sec, volume_dB):
        assert frequency_Hz <= Signal.sample_rate_Hz / 2

        super().__init__(duration_sec, volume_dB)

        self.frequency_Hz = frequency_Hz
        self.phase_deg = phase_deg

    @staticmethod
    def nyquist(phase_deg, duration_sec, volume_dB, factor=1):
        return Oscillator(
            Signal.sample_rate_Hz / (factor * 2.0), phase_deg, duration_sec, volume_dB
        )

    def sine(self):
        self.sample_buffer = Periodic.sine(
            self.frequency_Hz,
            self.phase_deg,
            self.duration_sec,
            self.volume_dB,
            Signal.sample_rate_Hz,
        )
        return self

    def sawtooth(self):
        self.sample_buffer = Periodic.sawtooth(
            self.frequency_Hz,
            self.phase_deg,
            self.duration_sec,
            self.volume_dB,
            Signal.sample_rate_Hz,
        )
        return self

    def triangle(self):
        self.sample_buffer = Periodic.triangle(
            self.frequency_Hz,
            self.phase_deg,
            self.duration_sec,
            self.volume_dB,
            Signal.sample_rate_Hz,
        )
        return self

    def square(self):
        self.sample_buffer = Periodic.square(
            self.frequency_Hz,
            self.phase_deg,
            self.duration_sec,
            self.volume_dB,
            Signal.sample_rate_Hz,
        )
        return self


class Event(Signal):
    def __init__(self, duration_sec, delay_sec, volume_dB):
        super().__init__(duration_sec, volume_dB)

        assert delay_sec < self.duration_sec

        self.delay_sec = delay_sec
        # self.event_sample = int(np.ceil(delay_sec * Signal.sample_rate_Hz))

    def impulse(self):
        self.sample_buffer = NonPeriodic.impulse(
            self.duration_sec, self.delay_sec, self.volume_dB, Signal.sample_rate_Hz
        )
        return self

    def step(self):
        self.sample_buffer = NonPeriodic.step(
            self.duration_sec, self.delay_sec, self.volume_dB, Signal.sample_rate_Hz
        )
        return self

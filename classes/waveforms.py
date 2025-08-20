import numpy as np
from utilities.helper_functions import dB_to_amplitude

class Periodic:
    @staticmethod
    def sine(frequency_Hz, phase_deg, duration_sec, volume_dB, sample_rate_Hz):
        num_samples = int(np.ceil(duration_sec * sample_rate_Hz))
        omega = 2 * np.pi * frequency_Hz / sample_rate_Hz
        phase_rad = np.deg2rad(phase_deg)
        amplitude = dB_to_amplitude(volume_dB)

        n = np.arange(num_samples)

        return amplitude * np.sin(omega * n + phase_rad)

    @staticmethod
    def sawtooth(frequency_Hz, phase_deg, duration_sec, volume_dB, sample_rate_Hz):
        num_samples = int(np.ceil(duration_sec * sample_rate_Hz))
        phase_rad = np.deg2rad(phase_deg)
        amplitude = dB_to_amplitude(volume_dB)

        n = np.arange(num_samples)
        ramp = (frequency_Hz * n / sample_rate_Hz + phase_rad / (2 * np.pi)) % 1

        return 2 * amplitude * ramp - amplitude

    @staticmethod
    def triangle(frequency_Hz, phase_deg, duration_sec, volume_dB, sample_rate_Hz):
        num_samples = int(np.ceil(duration_sec * sample_rate_Hz))
        phase_rad = np.deg2rad(phase_deg)
        amplitude = dB_to_amplitude(volume_dB)

        n = np.arange(num_samples)
        tri = (frequency_Hz * n / sample_rate_Hz + phase_rad / (2 * np.pi)) % 1

        return 2 * amplitude * np.abs(2 * tri - 1) - amplitude

    @staticmethod
    def square(frequency_Hz, phase_deg, duration_sec, volume_dB, sample_rate_Hz):
        amplitude = dB_to_amplitude(volume_dB)
        sinusoid = Periodic.sine(frequency_Hz, phase_deg, duration_sec, 0, sample_rate_Hz)
        return np.where(sinusoid >= 0, amplitude, -amplitude)

class NonPeriodic:
    @staticmethod
    def step(duration_sec, delay_sec, volume_dB, sample_rate_Hz):
        amplitude = dB_to_amplitude(volume_dB)
        sample_buffer = np.zeros(int(np.ceil(duration_sec * sample_rate_Hz)))
        event_sample = int(np.ceil(delay_sec * sample_rate_Hz))
        sample_buffer[event_sample:] = amplitude
        return sample_buffer
    
    @staticmethod
    def impulse(duration_sec, delay_sec, volume_dB, sample_rate_Hz):
        amplitude = dB_to_amplitude(volume_dB)
        sample_buffer = np.zeros(int(np.ceil(duration_sec * sample_rate_Hz)))
        event_sample = int(np.ceil(delay_sec * sample_rate_Hz))
        sample_buffer[event_sample] = amplitude
        return sample_buffer
import numpy as np
from scipy.signal import butter, sosfiltfilt, find_peaks
from scipy.ndimage import uniform_filter1d
from config import FS, LOW, HIGH, ORDER, SMOOTH, MIN_RR, PROMINENCE_FACTOR, ENERGY_WINDOW

def filter_signal(raw_data: np.ndarray, fs: float, **kwargs) -> np.ndarray:
    if not np.isfinite(fs) or fs <= 2*HIGH:
        raise ValueError("Частота дискретизации должна превышать 200 Гц")
    sos = butter(ORDER, [LOW,HIGH], btype="bandpass", fs=fs, output="sos")
    return uniform_filter1d(sosfiltfilt(sos, raw_data), size=SMOOTH, mode="nearest")

def detect_events(filtered_data: np.ndarray, fs: float, **kwargs) -> list:
    span = np.percentile(filtered_data, 99)-np.percentile(filtered_data, 5)
    if span <= 0:
        return []
    peaks, _ = find_peaks(filtered_data, distance=max(1,int(np.ceil(MIN_RR*fs))),
                         prominence=PROMINENCE_FACTOR*span)
    return peaks.tolist()

def extract_features(filtered_data: np.ndarray, event_indices: list, fs: float) -> dict:
    peaks = np.asarray(event_indices,dtype=int)
    hr = 60*fs/np.diff(peaks)
    # RMS огибающая: тренд энергии в единицах амплитуды.
    envelope = np.sqrt(uniform_filter1d(filtered_data**2, size=max(1,round(ENERGY_WINDOW*fs)),mode="nearest").clip(min=0))
    return {"mean_amplitude":float(np.mean(filtered_data)),
            "std_amplitude":float(np.std(filtered_data)),
            "hr_min_bpm":float(np.min(hr)) if hr.size else None,
            "hr_max_bpm":float(np.max(hr)) if hr.size else None,
            "hr_range_bpm":float(np.ptp(hr)) if hr.size else None,
            "mean_r_energy_deviation":float(np.mean(np.abs(filtered_data[peaks]-envelope[peaks]))) if peaks.size else None}

def process_biosignal(raw_signal_list: list, fs: float = FS) -> dict:
    raw_np = np.asarray(raw_signal_list,dtype=float)
    if raw_np.ndim != 1 or raw_np.size < 28 or not np.all(np.isfinite(raw_np)):
        raise ValueError("Нужны не менее 28 конечных числовых отсчетов")
    filtered_np = filter_signal(raw_np,fs)
    events = detect_events(filtered_np,fs)
    return {"raw_signal":raw_np.tolist(),"filtered_signal":filtered_np.tolist(),
            "detected_events":events,"calculated_features":extract_features(filtered_np,events,fs)}

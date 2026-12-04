"""Narrator treatment. bold(): slightly lower pitch, chest boost, presence, gentle compression (the series voice)."""
import sys, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
def bold(x, sr, semis=-1.5):
    """documentary 'bold' chain: slightly lower pitch, chest boost, presence, gentle compression"""
    if semis: x = librosa.effects.pitch_shift(x.astype(np.float32), sr=sr, n_steps=semis)
    low = sosfilt(butter(2, 220, 'low', fs=sr, output='sos'), x)
    pres = sosfilt(butter(2, [2500, 5000], 'band', fs=sr, output='sos'), x)
    y = x + 0.55*low + 0.25*pres
    env = np.convolve(np.abs(y), np.ones(240)/240, 'same'); thr = 0.25*env.max()
    gain = np.where(env > thr, (thr + (env - thr)/3)/np.maximum(env, 1e-6), 1.0)
    y = y*np.convolve(gain, np.ones(480)/480, 'same')
    return y/np.abs(y).max()*0.9

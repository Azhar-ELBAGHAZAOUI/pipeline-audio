from pydub import AudioSegment
from pydub.effects import low_pass_filter, high_pass_filter
import random

def bandpass(audio: AudioSegment, low: int, high: int):
    """
    Applique un filtre passe-bande entre low et high Hz.
    """
    audio = high_pass_filter(audio, low)
    audio = low_pass_filter(audio, high)
    return audio

def pitchshift(audio: AudioSegment, semitones: float):
    """
    Change la hauteur (pitch) de l'audio.
    Méthode simple : modifier la vitesse puis restituer la bonne frame_rate.
    """
    speed = 2 ** (semitones / 12)
    new_frame_rate = int(audio.frame_rate * speed)

    shifted = audio._spawn(audio.raw_data, overrides={'frame_rate': new_frame_rate})
    return shifted.set_frame_rate(audio.frame_rate)

def mixnoise(audio: AudioSegment, noise_level: float):
    """
    Ajoute du bruit aléatoire dans l'audio.
    noise_level entre [0, 1]
    """
    noise_data = bytes([
        int(128 + random.randint(-128, 127) * noise_level)
        for _ in range(len(audio.raw_data))
    ])

    noise = AudioSegment(
        data=noise_data,
        sample_width=audio.sample_width,
        frame_rate=audio.frame_rate,
        channels=audio.channels,
    )

    return audio.overlay(noise)

def combine(audio: AudioSegment, bg_path: str, bg_volume: float = -15):
    """
    Combine deux audios.
    bg_volume : valeur négative pour baisser le volume du fond
    """
    # Charger l'audio secondaire
    background = AudioSegment.from_file(bg_path)

    # Ajuster le volume du fond
    background = background + bg_volume

    # Ajuster la durée du fond à la durée du principal
    background = background[:len(audio)]

    # Superposition (mixage)
    mixed = audio.overlay(background)

    return mixed

from pydub import AudioSegment

def load_audio(filepath: str) -> AudioSegment:
    """
    Charge un fichier audio depuis un chemin donné.
    Retourne un objet AudioSegment.
    """
    return AudioSegment.from_file(filepath)

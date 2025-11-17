import yaml
from src.loader import load_audio
from src.transform import bandpass, pitchshift, mixnoise, combine

# Dictionnaire qui relie le nom YAML au fonction Python
TRANSFORM_MAP = {
    "combine": combine,
    "bandpass": bandpass,
    "pitchshift": pitchshift,
    "mixnoise": mixnoise,
     
}

def run_pipeline(config_path: str):
    """
    Exécute le pipeline complet : chargement, transformation, sauvegarde.
    """

    # Lecture du fichier YAML
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    input_path = config["input_path"]
    audio = load_audio(input_path)
    print(f"Audio chargé : {input_path}")

    # Application des effets
    for effect in config["effects"]:
        name = effect["name"]
        params = effect.get("params", {})

        print(f"Application de l'effet : {name} | paramètres : {params}")

        transform_fn = TRANSFORM_MAP[name]
        audio = transform_fn(audio, **params)

    # Sauvegarde
    base_name = config["output"]["base_name"]
    formats = config["output"]["formats"]

    for fmt in formats:
        output_path = f"data/processed/{base_name}.{fmt}"
        audio.export(output_path, format=fmt)
        print(f"Fichier exporté : {output_path}")


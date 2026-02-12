from questions import collect_inputs

def main() -> None:
    data = collect_inputs()
    print("\nRésumé des inputs:\n")
    
    print("\n✅ Résumé des inputs:\n")
    print(f"Idée : {data.idea}")
    print(f"Durée : {data.duration_seconds}s")
    print(f"Rythme : {data.pace}")
    print(f"Vibe : {data.vibe}")
    print(f"Voix-off : {'Oui' if data.has_voiceover else 'Non'}")
    if data.has_voiceover:
        print(f"Thème voix-off : {data.voiceover_theme}")
    print(f"Lieu : {data.location}")
    print(f"Contraintes : {data.extra_constraints or 'Aucune'}")


if __name__ == "__main__":
    main()
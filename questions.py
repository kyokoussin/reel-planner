from dataclasses import dataclass

@dataclass
class UserInputs : 
    idea : str
    duration_seconds : int
    pace : str
    vibe : str
    has_voiceover : bool
    voiceover_theme : str | None
    location : str
    extra_constraints : str | None

def ask_int(prompt : str, min_value : int, max_value : int) -> int:
    while True:

        raw = input(prompt).strip()

        try:
            value = int(raw)

        except ValueError:
            print("Réponse invalide. Écris un nombre.")
            continue

        if value < min_value or value > max_value:
            print(f"Choisis un nombre entre {min_value} et {max_value}.")
            continue

        return value

#duration = ask_int("Durée [secondes] : ", 5, 90)

def ask_yes_no(prompt : str) -> bool:
    while True:
        raw = input(prompt).strip().lower()

        if raw in ("oui","yes","o","y"):
            return True
        
        if raw in ("non","no","n"):
            return False
        
        print("Réponds par oui ou non.")

#voiceover = ask_yes_no("Y'a-t-il un voiceover? ")

def ask_choice(prompt : str, theme : str,  choices: list[str]) -> str:
    while True:
        print(f"\nChoisissez {theme} de votre reel parmis ces options:\n")

        for line in choices:
            print(line)

        raw = input(prompt).strip()

        try:
            value = int(raw)

        except ValueError:
            print("Réponse invalide. Écris un nombre.")
            continue

        if value < 1 or value > len(choices):
            print(f"Choisis un nombre entre 1 et {len(choices)}.")
            continue

        return choices[value-1]
    
#choice1 = ask_choice("Que préférez-vous parmis ces options?", choices = ["indiennes","asiatiques","latinas","noires","nordiques","américaines"])

def collect_inputs() -> UserInputs:
    print("Bienvenue dans l'outil Reel Planner! Veuillez répondre aux questions qui vont suivre pour que le résultat soit optimisé.\n")

    idea = input("Quelle est ton idée de reel?\n👉 ").strip()
    duration = ask_int("\nDurée du reel (en secondes): ", 5, 90)
    pace = ask_choice("\nRythme du reel : ", "le rythme", ["Ciné lent (~5s/plan)", "Story fluide (~4s/plan)", "Dynamique (~3s/plan)", "Hyper-cut TikTok (~1s/plan)"])
    vibe = ask_choice("\nVibe du reel : ", "la vibe", ["Chill / cosy", "Storytelling émotionnel", "Éducatif (mini-documentaire)", "ASMR (sons du geste)", "Ciné sombre (mystère / luxe)", "UGC naturel (authentique iPhone)", "Trend / meme (humour)"])
    has_voiceover = None
    has_voiceover = ask_yes_no("\nTon reel contient-il un voiceover? ")
    if has_voiceover == True:
        voiceover_theme = input("Quel est le thème de ce voiceover?\n👉 ")
    location = ask_choice("\nDans quel lieu vas-tu filmer? ", "le lieu de tournage", ["Intérieur uniquement", "Extérieur uniquement", "Les deux possibles"])
    extra_constraints = input("\nAutres contraintes (facultatif) ?\n👉 ").strip() or None 

    return UserInputs(idea, duration, pace, vibe, has_voiceover, voiceover_theme, location, extra_constraints)

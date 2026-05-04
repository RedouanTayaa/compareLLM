import os
import time
from dotenv import load_dotenv
from anthropic import Anthropic
from openai import OpenAI
from mistralai import Mistral
import pandas as pd

load_dotenv()

client_claude = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
model_claude = os.getenv("ANTHROPIC_MODEL")
client_openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model_openai = os.getenv("OPENAI_MODEL")
client_mistral = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
model_mistral = os.getenv("MISTRAL_MODEL")

print("✅ Clients initialisés")

TARIFS = {
    "Claude Sonnet 4.6":  {"entree": 3.0,  "sortie": 15.0},
    "GPT-4o mini":        {"entree": 0.15, "sortie": 0.60},
    "Mistral Small":      {"entree": 0.1,  "sortie": 0.3},
}

def appeler_claude(prompt: str, temperature: float = 0.7) -> dict:
    debut = time.time()
    reponse = client_claude.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}]
    )
    return {
        "modele": "Claude Sonnet 4.6",
        "reponse": reponse.content[0].text,
        "tokens_entree": reponse.usage.input_tokens,
        "tokens_sortie": reponse.usage.output_tokens,
        "temps_sec": round(time.time() - debut, 2)
    }

def appeler_gpt(prompt: str, temperature: float = 0.7) -> dict:
    debut = time.time()
    reponse = client_openai.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=1024,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}]
    )
    return {
        "modele": "GPT-4o mini",
        "reponse": reponse.choices[0].message.content,
        "tokens_entree": reponse.usage.prompt_tokens,
        "tokens_sortie": reponse.usage.completion_tokens,
        "temps_sec": round(time.time() - debut, 2)
    }

def appeler_mistral(prompt: str, temperature: float = 0.7) -> dict:
    debut = time.time()
    reponse = client_mistral.chat.complete(
        model="mistral-small-latest",
        max_tokens=1024,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}]
    )
    return {
        "modele": "Mistral Small",
        "reponse": reponse.choices[0].message.content,
        "tokens_entree": reponse.usage.prompt_tokens,
        "tokens_sortie": reponse.usage.completion_tokens,
        "temps_sec": round(time.time() - debut, 2)
    }

def comparer_llms(prompt: str, temperature: float = 0.7):
    print(f"\n{'='*60}")
    print(f"📝 PROMPT : {prompt}")
    print(f"🌡️  Température : {temperature}")
    print(f"{'='*60}\n")

    resultats = []
    for fn in [appeler_claude, appeler_gpt, appeler_mistral]:
        try:
            r = fn(prompt, temperature)
            resultats.append(r)
            print(f"── {r['modele']} ({r['temps_sec']}s | {r['tokens_sortie']} tokens) ──")
            print(r["reponse"])
            print()
        except Exception as e:
            print(f"❌ Erreur : {e}\n")

    return resultats

def calculer_cout(resultat: dict) -> float:
    tarif = TARIFS[resultat["modele"]]
    cout = (resultat["tokens_entree"] / 1_000_000 * tarif["entree"]
          + resultat["tokens_sortie"] / 1_000_000 * tarif["sortie"])
    return round(cout, 6)

def tableau_recap(tous_les_resultats: list[list[dict]]):
    lignes = []
    for resultats in tous_les_resultats:
        for r in resultats:
            lignes.append({
                "Modèle":          r["modele"],
                "Tokens entrée":   r["tokens_entree"],
                "Tokens sortie":   r["tokens_sortie"],
                "Temps (s)":       r["temps_sec"],
                "Coût ($)":        calculer_cout(r),
            })

    df = pd.DataFrame(lignes)
    resume = df.groupby("Modèle").agg({
        "Tokens entrée":  "sum",
        "Tokens sortie":  "sum",
        "Temps (s)":      "mean",
        "Coût ($)":       "sum",
    }).round(6)

    resume.columns = ["Total tokens entrée", "Total tokens sortie", "Temps moyen (s)", "Coût total ($)"]
    return resume

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    all_results = []
    prompts = {
        "factuel": "Quelle est la différence entre la RAM et le stockage SSD ? Explique en 3 phrases.",
        "creatif": "Écris le début d'une histoire courte dont le héros est un développeur qui découvre que son IA a développé des émotions.",
        "raisonnement": "J'ai 3 boîtes. L'une contient deux balles rouges, l'autre deux balles bleues, la troisième une de chaque. Les étiquettes sont toutes mal placées. Je pioche une balle rouge dans une boîte étiquetée 'mixte'. Quelle est la couleur de l'autre balle dans cette boîte ? Explique ton raisonnement étape par étape."
    }

    for prompt in prompts:
        for temp in [0.1, 0.5, 1]:
            resultat = comparer_llms(prompts[prompt], temp)
            all_results.append(resultat)

    print(tableau_recap(all_results))

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

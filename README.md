# NotebookCompare

Outil de benchmark et de comparaison de modeles de langage (LLM). Il evalue les performances de **Claude Sonnet 4.6**, **GPT-4o mini** et **Mistral Small** sur differents types de prompts et niveaux de temperature.

## Fonctionnalites

- Comparaison de 3 LLMs sur des prompts factuels, creatifs et de raisonnement
- Test a 3 niveaux de temperature (0.1, 0.5, 1.0)
- Mesure du temps de reponse, des tokens utilises et du cout par modele
- Tableau recapitulatif agrege avec pandas

## Modeles evalues

| Modele | Cout entree ($/M tokens) | Cout sortie ($/M tokens) |
|---|---|---|
| Claude Sonnet 4.6 | 3.00 | 15.00 |
| GPT-4o mini | 0.15 | 0.60 |
| Mistral Small | 0.10 | 0.30 |

## Pre-requis

- Python 3.9+
- [uv](https://docs.astral.sh/uv/) (recommande) ou pip
- Des cles API pour Anthropic, OpenAI et Mistral

## Installation

```bash
# Cloner le projet
git clone <url-du-repo>
cd NotebookCompare

# Installer les dependances
uv sync
```

## Configuration

Creer un fichier `.env` a la racine du projet avec vos cles API :

```env
ANTHROPIC_API_KEY=votre_cle_anthropic
OPENAI_API_KEY=votre_cle_openai
MISTRAL_API_KEY=votre_cle_mistral
```

## Utilisation

```bash
python main.py
```

Le script execute 9 comparaisons (3 prompts x 3 temperatures) et affiche pour chaque modele la reponse, le nombre de tokens, le temps d'execution, puis un tableau recapitulatif final avec les couts et statistiques agregees.
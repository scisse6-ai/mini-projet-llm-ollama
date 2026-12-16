# 🤖 Assistant conversationnel local avec Ollama

Mini-projet Python : un assistant conversationnel basé sur un LLM **local** (Ollama) avec une interface **Streamlit**.

## Fonctionnalités
- Conversation multi-tours avec historique
- Choix du modèle LLM (liste récupérée depuis Ollama)
- Prompt système modifiable
- Nouvelle conversation (réinitialisation)
- Gestion des erreurs (Ollama éteint, modèle absent, timeout)
- **Bonus** : streaming des réponses, réglage de la température, export TXT, statistiques

## Structure
```
mini-projet-llm-ollama/
├── app.py            # Interface Streamlit
├── llm.py            # Appels HTTP à l'API Ollama
├── config.py         # Configuration (URL, modèle, prompt système)
├── requirements.txt
├── utils/history.py  # Gestion de l'historique
└── screenshots/      # Captures d'écran
```

## Installation
1. Installer Ollama : https://ollama.com/download
2. Télécharger un modèle :
   ```bash
   qwen3.5:2b
   qwen3.5:2b  # test dans le terminal
   ```
3. Cloner le dépôt et installer les dépendances :
   ```bash
   git clone https://github.com/<votre-compte>/mini-projet-llm-ollama.git
   cd mini-projet-llm-ollama
   python -m venv .venv
   source .venv/bin/activate        # Windows : .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Exécution
Vérifier qu'Ollama tourne (`ollama serve`), puis :
```bash
streamlit run app.py
```
L'application s'ouvre sur http://localhost:8501.

## Présentation du modèle utilisé : Llama 3.2 (3B)
| Caractéristique | Valeur |
|---|---|
| Éditeur | Meta |
| Architecture | Transformer (décodeur) |
| Paramètres | 3 milliards |
| Fenêtre de contexte | 128 000 tokens |
| Quantification (Ollama) | Q4_K_M, environ 2 Go |
| Langues | Multilingue (dont français) |
| Points forts | Léger, rapide sur CPU, bon pour le dialogue |

Un LLM prédit le mot (token) suivant à partir du contexte ; Ollama l'exécute en local, sans API payante ni envoi de données à l'extérieur.
Vous pouvez changer de modèle (Mistral, Gemma…) depuis la barre latérale après un `ollama pull <modèle>`.

## Captures d'écran
![Interface]<img width="1343" height="630" alt="Capture d’écran 2026-12-16 223939" src="https://github.com/user-attachments/assets/fd8b6725-6af2-440e-8e54-6c8e675be882" />



)

## Auteur
<sokhnacisse>

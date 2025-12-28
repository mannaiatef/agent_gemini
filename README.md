# Agent Gemini

Petit projet démontrant un agent simple utilisant l'API `google-genai` (Gemini).

**Contenu**
- `agent_gemini.py` : script principal qui crée un client Gemini, expose quelques outils simples et envoie des prompts au modèle.

**Prérequis**
- Python 3.10+
- Installer la dépendance :

```bash
pip install google-genai
```

**Configuration**
1. Ne mettez jamais votre clé API en dur dans le code.
2. Exportez la variable d'environnement `GOOGLE_API_KEY` avant d'exécuter :

PowerShell (Windows):

```powershell
$env:GOOGLE_API_KEY = "VOTRE_CLE"
python agent_gemini.py
```

Linux / macOS :

```bash
export GOOGLE_API_KEY="VOTRE_CLE"
python agent_gemini.py
```

**Sécurité**
- Le fichier `agent_gemini.py` a été modifié pour lire la clé depuis `GOOGLE_API_KEY`.
- Ne commitez jamais vos clés : utilisez `.env` ou des secrets CI pour le déploiement.

**Publier sur GitHub**
Le dépôt distant suggéré : https://github.com/mannaiatef/agent_gemini.git

**Exécution**
- Lancer : `python agent_gemini.py` (après avoir défini la variable d'environnement).

---
_Généré automatiquement — vérifiez et adaptez avant utilisation en production._

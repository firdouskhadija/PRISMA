# PRISMA - Moteur de Sentiment Financier en Temps Réel

**créé par Khadija Firdous**

PRISMA est un système d'analyse financière avancé qui exploite le Traitement du Langage Naturel (NLP) pour analyser les actualités du marché en temps réel et générer des signaux de trading exploitables. Propulsé par **FinBERT**, un modèle NLP pré-entraîné spécifiquement conçu pour le domaine financier, PRISMA diffuse des données en direct, évalue le sentiment et visualise les perspectives du marché sur un tableau de bord **Glassmorphism** moderne et époustouflant.

![Tableau de bord PRISMA](./dashboard_preview.png)

## 🚀 Fonctionnalités

*   **Analyse de Sentiment en Temps Réel** : Utilise `ProsusAI/finbert` pour analyser les titres et résumés d'actualités financières avec une grande précision.
*   **Données de Marché en Direct** : S'intègre à l'API **Finnhub** pour diffuser les cours des actions et les actualités des entreprises en temps réel.
*   **Génération de Signaux Intelligente** : Traduit automatiquement les scores de sentiment (Positif, Négatif, Neutre) en signaux de trading (ACHETER, VENDRE, CONSERVER).
*   **UI/UX Moderne** : Construit avec **Streamlit** et doté d'un design CSS Glassmorphism personnalisé pour une apparence premium et futuriste.
*   **Visualisations Interactives** : Graphiques dynamiques propulsés par **Plotly** pour suivre les mouvements de prix et l'historique du sentiment.

## 🛠️ Pile Technologique

*   **Python 3.8+**
*   **Streamlit** : Pour le tableau de bord web interactif.
*   **PyTorch & Transformers** : Pour exécuter le modèle FinBERT.
*   **Finnhub-Python** : Pour accéder aux données des marchés financiers.
*   **Plotly** : Pour les graphiques en temps réel.
*   **Pandas & NumPy** : Pour une manipulation efficace des données.

## 📂 Structure du Projet

```bash
financial-sentiment-transformers/
├── data/                   # Stockage des données
├── notebooks/              # Notebooks Jupyter pour l'expérimentation
├── src/
│   ├── dashboard/
│   │   └── app.py          # Application principale Streamlit
│   ├── data_stream/
│   │   └── finnhub_api.py  # Wrapper client API Finnhub
│   ├── model/
│   │   ├── finbert_model.py # Chargeur du modèle FinBERT
│   │   └── inference.py    # Logique de prédiction du sentiment
│   ├── preprocessing/
│   │   └── text_cleaning.py # Utilitaires de normalisation de texte
│   └── trading/
│       └── signal_generation.py # Logique pour les signaux ACHETER/VENDRE
├── .env                    # Variables d'environnement (Clés API)
├── requirements.txt        # Dépendances du projet
└── README.md               # Documentation du projet
```

## ⚙️ Installation

1.  **Cloner le dépôt** :
    ```bash
    git clone https://github.com/firdouskhadija/PRISMA.git
    cd financial-sentiment-transformers
    ```

2.  **Créer un environnement virtuel** (recommandé) :
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```

3.  **Installer les dépendances** :
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configurer la Clé API** :
    *   Obtenez une clé API gratuite sur [Finnhub.io](https://finnhub.io/).
    *   Créez un fichier `.env` à la racine du répertoire (ou utilisez la barre latérale dans l'application) :
        ```env
        FINNHUB_API_KEY=votre_cle_api_ici
        ```

## 🖥️ Utilisation

Lancez l'application tableau de bord localement :

```bash
streamlit run src/dashboard/app.py
```

L'application s'ouvrira dans votre navigateur web par défaut à l'adresse `http://localhost:8501`.

1.  Entrez un **Symbole Boursier** (ex: AAPL, TSLA, NVDA) dans la barre latérale.
2.  Entrez votre **Clé API Finnhub** (si elle n'est pas définie dans `.env`).
3.  Cliquez sur **Start Engine** (Démarrer le Moteur) pour commencer l'analyse en temps réel.

## 🤝 Crédits

**Développeuse Principale** : Khadija Firdous

Un grand merci à la communauté open-source pour les outils incroyables (Hugging Face, Streamlit) qui ont rendu ce projet possible.

## 📄 Licence

Ce projet est sous licence MIT - voir le fichier LICENSE pour plus de détails.

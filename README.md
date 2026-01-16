# J-guide 🏆

Guide interactif pour la Coupe d'Afrique des Nations (AFCON) avec accès aux données en temps réel via API.

## 📋 Fonctionnalités

1. **🏟️ Liste des équipes** - Consultez toutes les équipes participantes à l'AFCON
2. **⭐ Meilleurs joueurs** - Découvrez les joueurs avec les meilleures notes
3. **⚽ Top buteurs** - Suivez le classement des buteurs
4. **📊 Classement** - Visualisez le classement des groupes
5. **📅 Prochains matchs** - Consultez le calendrier des matchs
6. **📈 Statistiques** - Accédez aux statistiques générales de la compétition

## 🚀 Installation

1. Clonez ce repository:
```bash
git clone https://github.com/oussama-amastik/J-guide.git
cd J-guide
```

2. Installez les dépendances:
```bash
pip install -r requirements.txt
```

3. Obtenez une clé API gratuite:
   - Visitez [API-Football](https://www.api-football.com/)
   - Inscrivez-vous et obtenez votre clé API gratuite
   - Vous aurez droit à 100 requêtes par jour avec le plan gratuit

## 🎮 Utilisation

Lancez le programme:
```bash
python afcon.py
```

Entrez votre clé API lorsque demandé, puis naviguez dans le menu interactif en sélectionnant les options de 1 à 6.

## 📝 Configuration

Le programme utilise l'API-Football pour récupérer les données. Les paramètres par défaut sont:
- **League ID**: 20 (AFCON)
- **Saison**: 2025 (modifiable dans le code)

## 🔧 Structure du code

- `AFCONGuide`: Classe principale gérant les appels API
  - `get_teams()`: Récupère les équipes
  - `get_top_scorers()`: Récupère les buteurs
  - `get_top_players_rating()`: Récupère les meilleurs joueurs
  - `get_standings()`: Récupère le classement
  - `get_fixtures()`: Récupère les matchs
  - `get_statistics()`: Récupère les statistiques

## 🌟 Exemple de sortie

```
🏆 GUIDE AFCON - African Cup of Nations 🏆
==================================================

📋 Menu Principal:
1. 🏟️  Liste des équipes participantes
2. ⭐  Meilleurs joueurs par note
3. ⚽  Top buteurs
4. 📊  Classement des groupes
5. 📅  Prochains matchs
6. 📈  Statistiques générales
0. ❌  Quitter
```

## 📦 Dépendances

- `requests`: Pour les appels API HTTP
- `python-dateutil`: Pour le traitement des dates

## 🤝 Contribution

Les contributions sont les bienvenues! N'hésitez pas à ouvrir une issue ou un pull request.

## 📄 Licence

Ce projet est open source et disponible sous licence MIT.

## ⚠️ Notes

- La clé API gratuite permet 100 requêtes par jour
- Certaines données peuvent ne pas être disponibles selon la saison
- Assurez-vous d'avoir une connexion Internet active
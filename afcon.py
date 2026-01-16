import requests
import json
from datetime import datetime


class AFCONGuide:
    def __init__(self, api_key):
        """
        Initialise le guide AFCON avec la clé API
        """
        self.api_key = api_key
        self.base_url = "https://livescore-api.com/api-client/leagues/table.json?key=demo_key&secret=demo_secret&competition_id=227&group=B"
        self.headers = {
            'x-apisports-key': self.api_key
        }
        # ID de la compétition AFCON (peut varier selon l'année)
        self.league_id = 20  # AFCON ID
        self.season = 2025  # Année actuelle

    def make_request(self, endpoint, params=None):
        """
        Effectue une requête API
        """
        try:
            url = f"{self.base_url}/{endpoint}"
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Erreur lors de la requête: {e}")
            return None

    def get_teams(self):
        """
        Récupère la liste des équipes participantes à l'AFCON
        """
        print("\n🏆 Équipes participantes à l'AFCON\n" + "="*50)
        
        params = {
            'league': self.league_id,
            'season': self.season
        }
        
        data = self.make_request('teams', params)
        
        if data and data.get('response'):
            teams = data['response']
            for idx, team in enumerate(teams, 1):
                team_info = team['team']
                print(f"{idx}. {team_info['name']} ({team_info['country']})")
                print(f"   Fondé en: {team_info.get('founded', 'N/A')}")
                print(f"   Stade: {team.get('venue', {}).get('name', 'N/A')}")
                print()
        else:
            print("Aucune équipe trouvée ou erreur API")

    def get_top_scorers(self):
        """
        Récupère les meilleurs buteurs de l'AFCON
        """
        print("\n⚽ Top Buteurs de l'AFCON\n" + "="*50)
        
        params = {
            'league': self.league_id,
            'season': self.season
        }
        
        data = self.make_request('players/topscorers', params)
        
        if data and data.get('response'):
            scorers = data['response'][:10]  # Top 10
            for idx, player_data in enumerate(scorers, 1):
                player = player_data['player']
                stats = player_data['statistics'][0]
                goals = stats['goals']['total'] or 0
                
                print(f"{idx}. {player['name']}")
                print(f"   Équipe: {stats['team']['name']}")
                print(f"   Buts: {goals}")
                print(f"   Matchs joués: {stats['games']['appearences']}")
                print()
        else:
            print("Aucun buteur trouvé ou erreur API")

    def get_top_players_rating(self):
        """
        Récupère les joueurs avec les meilleures notes
        """
        print("\n⭐ Meilleurs joueurs par note\n" + "="*50)
        
        params = {
            'league': self.league_id,
            'season': self.season
        }
        
        data = self.make_request('players/topassists', params)
        
        if data and data.get('response'):
            players = data['response'][:10]  # Top 10
            for idx, player_data in enumerate(players, 1):
                player = player_data['player']
                stats = player_data['statistics'][0]
                rating = stats['games'].get('rating', 'N/A')
                
                print(f"{idx}. {player['name']}")
                print(f"   Équipe: {stats['team']['name']}")
                print(f"   Note moyenne: {rating}")
                print(f"   Passes décisives: {stats['goals'].get('assists', 0)}")
                print()
        else:
            print("Aucun joueur trouvé ou erreur API")

    def get_standings(self):
        """
        Récupère le classement de l'AFCON
        """
        print("\n📊 Classement de l'AFCON\n" + "="*50)
        
        params = {
            'league': self.league_id,
            'season': self.season
        }
        
        data = self.make_request('standings', params)
        
        if data and data.get('response'):
            standings = data['response'][0]['league']['standings']
            for group in standings:
                if group:
                    print(f"\n--- {group[0]['group']} ---")
                    for team in group:
                        print(f"{team['rank']}. {team['team']['name']}")
                        print(f"   Points: {team['points']} | J: {team['all']['played']} | "
                              f"V: {team['all']['win']} | N: {team['all']['draw']} | "
                              f"D: {team['all']['lose']}")
                        print(f"   Buts: {team['all']['goals']['for']}:{team['all']['goals']['against']}")
        else:
            print("Aucun classement trouvé ou erreur API")

    def get_fixtures(self):
        """
        Récupère les prochains matchs de l'AFCON
        """
        print("\n📅 Prochains matchs\n" + "="*50)
        
        params = {
            'league': self.league_id,
            'season': self.season,
            'next': 10
        }
        
        data = self.make_request('fixtures', params)
        
        if data and data.get('response'):
            fixtures = data['response']
            for fixture in fixtures:
                date = datetime.strptime(fixture['fixture']['date'], '%Y-%m-%dT%H:%M:%S%z')
                home = fixture['teams']['home']['name']
                away = fixture['teams']['away']['name']
                
                print(f"{date.strftime('%d/%m/%Y %H:%M')}")
                print(f"   {home} vs {away}")
                print(f"   Stade: {fixture['fixture']['venue']['name']}")
                print()
        else:
            print("Aucun match trouvé ou erreur API")

    def get_statistics(self):
        """
        Récupère les statistiques générales de l'AFCON
        """
        print("\n📈 Statistiques générales\n" + "="*50)
        
        params = {
            'league': self.league_id,
            'season': self.season
        }
        
        # Récupère quelques statistiques
        data = self.make_request('fixtures', params)
        
        if data and data.get('response'):
            fixtures = data['response']
            total_matches = len(fixtures)
            finished = sum(1 for f in fixtures if f['fixture']['status']['short'] == 'FT')
            total_goals = sum(f['goals']['home'] + f['goals']['away'] 
                            for f in fixtures 
                            if f['goals']['home'] is not None)
            
            print(f"Total de matchs: {total_matches}")
            print(f"Matchs terminés: {finished}")
            print(f"Total de buts: {total_goals}")
            if finished > 0:
                print(f"Moyenne de buts par match: {total_goals/finished:.2f}")
        else:
            print("Statistiques non disponibles")


def display_menu():
    """
    Affiche le menu principal
    """
    print("\n" + "="*50)
    print("🏆 GUIDE AFCON - African Cup of Nations 🏆")
    print("="*50)
    print("\n📋 Menu Principal:")
    print("1. 🏟️  Liste des équipes participantes")
    print("2. ⭐  Meilleurs joueurs par note")
    print("3. ⚽  Top buteurs")
    print("4. 📊  Classement des groupes")
    print("5. 📅  Prochains matchs")
    print("6. 📈  Statistiques générales")
    print("0. ❌  Quitter")
    print("="*50)


def main():
    """
    Fonction principale
    """
    print("\n🔑 Configuration de l'API")
    print("-" * 50)
    
    # Demander la clé API (ou utiliser une clé par défaut)
    api_key = input("Entrez votre clé API (ou appuyez sur Entrée pour utiliser une démo): ").strip()
    
    if not api_key:
        print("\n⚠️  Utilisation du mode démo")
        print("Pour obtenir votre clé API gratuite:")
        print("👉 Visitez: https://www.api-football.com/")
        print("👉 Inscrivez-vous et obtenez votre clé API")
        api_key = "YOUR_API_KEY_HERE"  # Clé par défaut
    
    guide = AFCONGuide(api_key)
    
    while True:
        display_menu()
        choice = input("\n👉 Votre choix: ").strip()
        
        if choice == '1':
            guide.get_teams()
        elif choice == '2':
            guide.get_top_players_rating()
        elif choice == '3':
            guide.get_top_scorers()
        elif choice == '4':
            guide.get_standings()
        elif choice == '5':
            guide.get_fixtures()
        elif choice == '6':
            guide.get_statistics()
        elif choice == '0':
            print("\n👋 Au revoir! Merci d'avoir utilisé AFCON Guide!")
            break
        else:
            print("\n❌ Choix invalide. Veuillez réessayer.")
        
        input("\n⏎ Appuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    main()

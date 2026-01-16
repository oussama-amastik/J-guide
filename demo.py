"""
Script de démonstration du J-guide AFCON
Ce fichier montre comment le programme fonctionne avec des données de test
"""


def demo_menu():
    """
    Démontre le menu et les fonctionnalités disponibles
    """
    
    print("\n" + "="*60)
    print("🏆 DÉMONSTRATION - GUIDE AFCON 🏆")
    print("="*60)
    
    print("\n📋 Fonctionnalités disponibles:")
    print("-" * 60)
    
    # Démo 1: Équipes
    print("\n1️⃣  LISTE DES ÉQUIPES PARTICIPANTES")
    print("   Exemple de sortie:")
    demo_teams = [
        ("Égypte", "Le Caire", "1921"),
        ("Sénégal", "Dakar", "1960"),
        ("Maroc", "Rabat", "1956"),
        ("Nigeria", "Abuja", "1945"),
        ("Cameroun", "Yaoundé", "1959"),
    ]
    for idx, (pays, ville, annee) in enumerate(demo_teams, 1):
        print(f"   {idx}. {pays} ({ville})")
        print(f"      Fondé en: {annee}")
    
    # Démo 2: Meilleurs joueurs
    print("\n2️⃣  MEILLEURS JOUEURS PAR NOTE")
    print("   Exemple de sortie:")
    demo_players = [
        ("Mohamed Salah", "Égypte", "8.9", "5"),
        ("Sadio Mané", "Sénégal", "8.7", "4"),
        ("Riyad Mahrez", "Algérie", "8.5", "3"),
    ]
    for idx, (nom, equipe, note, passes) in enumerate(demo_players, 1):
        print(f"   {idx}. {nom}")
        print(f"      Équipe: {equipe}")
        print(f"      Note moyenne: {note}")
        print(f"      Passes décisives: {passes}")
    
    # Démo 3: Top buteurs
    print("\n3️⃣  TOP BUTEURS")
    print("   Exemple de sortie:")
    demo_scorers = [
        ("Victor Osimhen", "Nigeria", "8", "6"),
        ("Mohamed Salah", "Égypte", "7", "6"),
        ("Sadio Mané", "Sénégal", "6", "5"),
    ]
    for idx, (nom, equipe, buts, matchs) in enumerate(demo_scorers, 1):
        print(f"   {idx}. {nom}")
        print(f"      Équipe: {equipe}")
        print(f"      Buts: {buts}")
        print(f"      Matchs joués: {matchs}")
    
    # Démo 4: Classement
    print("\n4️⃣  CLASSEMENT DES GROUPES")
    print("   Exemple de sortie:")
    print("   --- Groupe A ---")
    demo_standings = [
        ("Égypte", "9", "3", "3-0-0", "7:2"),
        ("Sénégal", "6", "3", "2-0-1", "5:3"),
        ("Nigeria", "3", "3", "1-0-2", "4:5"),
        ("Guinée", "0", "3", "0-0-3", "2:8"),
    ]
    for idx, (equipe, pts, j, forme, buts) in enumerate(demo_standings, 1):
        print(f"   {idx}. {equipe}")
        print(f"      Points: {pts} | J: {j} | Forme: {forme} | Buts: {buts}")
    
    # Démo 5: Prochains matchs
    print("\n5️⃣  PROCHAINS MATCHS")
    print("   Exemple de sortie:")
    print("   18/01/2026 21:00")
    print("   Égypte vs Maroc")
    print("   Stade: Cairo International Stadium")
    print()
    print("   19/01/2026 18:00")
    print("   Sénégal vs Nigeria")
    print("   Stade: Stade Abdoulaye Wade")
    
    # Démo 6: Statistiques
    print("\n6️⃣  STATISTIQUES GÉNÉRALES")
    print("   Exemple de sortie:")
    print("   Total de matchs: 48")
    print("   Matchs terminés: 32")
    print("   Total de buts: 89")
    print("   Moyenne de buts par match: 2.78")
    
    print("\n" + "="*60)
    print("📝 NOTES:")
    print("   • Les données réelles proviennent de l'API Football")
    print("   • Clé API gratuite: 100 requêtes/jour")
    print("   • Inscription: https://www.api-football.com/")
    print("="*60)
    
    print("\n🚀 Pour utiliser le programme complet:")
    print("   1. Obtenez votre clé API sur api-football.com")
    print("   2. Exécutez: python afcon.py")
    print("   3. Entrez votre clé API")
    print("   4. Profitez des données en temps réel!")
    
    print("\n✨ Bon match! 🏆\n")


if __name__ == "__main__":
    demo_menu()

import yt_dlp
import os
import sys

def download_channel(channel_url, output_folder="downloads"):
    """
    Télécharge toutes les vidéos d'une chaîne YouTube
    
    Args:
        channel_url: URL de la chaîne YouTube (ex: https://www.youtube.com/@nomdelachaine)
        output_folder: Dossier de destination pour les vidéos
    """
    
    # Créer le dossier de téléchargement s'il n'existe pas
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # Configuration de yt-dlp
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Meilleure qualité disponible
        'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),  # Nom du fichier
        'ignoreerrors': True,  # Continue même si une vidéo échoue
        'no_warnings': False,
        'progress_hooks': [progress_hook],  # Afficher la progression
        'merge_output_format': 'mp4',  # Fusionner en MP4
        'quiet': False,
        'no_color': False,
        'extractor_args': {'youtube': {'player_client': ['android', 'web']}},  # Utiliser plusieurs clients
    }
    
    print(f"Début du téléchargement depuis: {channel_url}")
    print(f"Destination: {output_folder}\n")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Télécharger toutes les vidéos de la chaîne
            ydl.download([channel_url])
        
        print("\n✓ Téléchargement terminé!")
        
    except Exception as e:
        print(f"\n✗ Erreur: {e}")
        sys.exit(1)

def progress_hook(d):
    """Affiche la progression du téléchargement"""
    if d['status'] == 'downloading':
        print(f"\rTéléchargement: {d['filename']} - {d.get('_percent_str', 'N/A')}", end='')
    elif d['status'] == 'finished':
        print(f"\n✓ Téléchargé: {d['filename']}")

if __name__ == "__main__":
    print("=== Téléchargeur de chaîne YouTube ===\n")
    
    # Demander l'URL de la chaîne
    if len(sys.argv) > 1:
        channel_url = sys.argv[1]
    else:
        channel_url = input("Entre l'URL de la chaîne YouTube: ").strip()
    
    # Demander le dossier de destination (optionnel)
    output_folder = input("Dossier de destination (appuie sur Entrée pour 'downloads'): ").strip()
    if not output_folder:
        output_folder = "downloads"
    
    # Lancer le téléchargement
    download_channel(channel_url, output_folder)

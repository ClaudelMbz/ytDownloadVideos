import yt_dlp
import os
import sys

def download_channel(channel_url, output_folder="downloads"):
    """
    Télécharge toutes les vidéos d'une chaîne YouTube (version alternative plus robuste)
    """
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # Configuration optimisée pour éviter les erreurs
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
        'ignoreerrors': True,
        'no_warnings': False,
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'extractor_args': {
            'youtube': {
                'player_client': ['android'],
                'skip': ['hls', 'dash']
            }
        },
    }
    
    print(f"Début du téléchargement depuis: {channel_url}")
    print(f"Destination: {output_folder}\n")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([channel_url])
        
        print("\n✓ Téléchargement terminé!")
        
    except KeyboardInterrupt:
        print("\n\n⚠ Téléchargement interrompu par l'utilisateur")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("=== Téléchargeur de chaîne YouTube (Version Alternative) ===\n")
    
    if len(sys.argv) > 1:
        channel_url = sys.argv[1]
    else:
        channel_url = input("Entre l'URL de la chaîne YouTube: ").strip()
    
    output_folder = input("Dossier de destination (appuie sur Entrée pour 'downloads'): ").strip()
    if not output_folder:
        output_folder = "downloads"
    
    download_channel(channel_url, output_folder)

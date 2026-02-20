# Téléchargeur de Chaîne YouTube

Application simple pour télécharger toutes les vidéos d'une chaîne YouTube.

## Installation

1. Installe les dépendances:
```bash
pip install -r requirements.txt
```

## Utilisation

### Méthode 1: Mode interactif
```bash
python downloader.py
```
Le script te demandera l'URL de la chaîne.

### Méthode 2: Avec argument
```bash
python downloader.py "https://www.youtube.com/@nomdelachaine"
```

## Formats d'URL acceptés

- `https://www.youtube.com/@nomdelachaine`
- `https://www.youtube.com/c/nomdelachaine`
- `https://www.youtube.com/channel/ID_DE_LA_CHAINE`
- `https://www.youtube.com/@nomdelachaine/videos`

## Notes

- Les vidéos sont téléchargées dans le dossier `downloads` par défaut
- Le téléchargement peut prendre du temps pour ~70 vidéos
- La meilleure qualité disponible est automatiquement sélectionnée

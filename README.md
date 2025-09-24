# Utilitaires d'Automatisation Windows 🖥️

Collection de fonctions Python utiles pour l'automatisation de tâches sous Windows. Ces utilitaires permettent d'interagir avec les fenêtres système, simuler des clics, récupérer des informations d'écran et extraire du texte via OCR.

## 🎯 Fonctionnalités

### 🔐 État des Touches de Verrouillage
- **Caps Lock** : Vérification de l'état de la touche Verr Maj
- **Scroll Lock** : Vérification de l'état de la touche Arrêt Défil

### 🖱️ Simulation de Clics
- **Clics ciblés** : Simulation de clics gauche/droit sur des fenêtres spécifiques
- **Contrôle par handle** : Interaction directe avec les fenêtres via leur identifiant

### ⌨️ Envoi de Touches
- **Touches fonction** : Envoi de touches spéciales (F1, F2, etc.)
- **Ciblage fenêtre** : Envoi vers des applications spécifiques

### 🔍 Gestion des Fenêtres
- **Énumération** : Liste de toutes les fenêtres visibles
- **Informations** : Récupération des titres et handles

### 🎨 Analyse Visuelle
- **Couleurs** : Récupération de la couleur d'un pixel spécifique
- **OCR** : Extraction de texte depuis une zone d'écran

## 📚 Documentation des Fonctions

### État des Touches

```python
def is_caps_lock_on() -> bool
```
Vérifie si la touche Caps Lock est activée.

```python
def is_scroll_lock_on() -> bool
```
Vérifie si la touche Scroll Lock est activée.

### Simulation de Clics

```python
def clickLeft_pixel(handle: int, x: int, y: int) -> None
```
Simule un clic gauche à la position (x, y) d'une fenêtre donnée.

- `handle` : Identifiant de la fenêtre cible
- `x, y` : Coordonnées relatives à la fenêtre

```python
def clickRight_pixel(handle: int, x: int, y: int) -> None
```
Simule un clic droit à la position (x, y) d'une fenêtre donnée.

### Touches Spéciales

```python
def press_F1(handle: int) -> None
```
Envoie un appui sur la touche F1 à une fenêtre spécifique.

### Gestion des Fenêtres

```python
def get_all_window_titles() -> dict
```
Récupère les titres de toutes les fenêtres visibles.

**Retourne** : `{handle: titre_fenetre}`

### Analyse Visuelle

```python
def recup_color_pixel(handle: int, x: int, y: int) -> str
```
Récupère la couleur d'un pixel dans une fenêtre donnée.

**Retourne** : Couleur en format hexadécimal `#rrggbb`

```python
def recup_text(x1: int, y1: int, x2: int, y2: int, font: str = 'eng') -> str
```
Capture une zone de l'écran et extrait le texte avec Tesseract OCR.

- `x1, y1` : Coin supérieur gauche
- `x2, y2` : Coin inférieur droit  
- `font` : Langue du modèle Tesseract ('eng', 'fra', etc.)

## 🛠️ Installation et Prérequis

### Dépendances Python
```bash
pip install pyautogui opencv-python pytesseract pywin32 mouse
```

### Tesseract OCR
1. Télécharger depuis : https://github.com/UB-Mannheim/tesseract/wiki
2. Installer dans : `C:\Program Files\Tesseract-OCR\`
3. Ajouter au PATH système (optionnel)

### Vérification de l'installation
```python
import pytesseract
pytesseract.get_tesseract_version()
```

## 💡 Exemples d'Utilisation

### Vérifier l'état des touches de verrouillage
```python
if is_caps_lock_on():
    print("Caps Lock est activé")

if is_scroll_lock_on():
    print("Scroll Lock est activé")
```

### Lister toutes les fenêtres ouvertes
```python
windows = get_all_window_titles()
for handle, title in windows.items():
    print(f"Handle: {handle}, Titre: {title}")
```

### Simuler un clic sur une fenêtre spécifique
```python
# Trouver une fenêtre par son titre
windows = get_all_window_titles()
for handle, title in windows.items():
    if "Notepad" in title:
        clickLeft_pixel(handle, 100, 50)  # Clic à (100, 50)
        break
```

### Récupérer la couleur d'un pixel
```python
windows = get_all_window_titles()
handle = list(windows.keys())[0]  # Première fenêtre
color = recup_color_pixel(handle, 10, 10)
print(f"Couleur du pixel: {color}")
```

### Extraire du texte d'une zone d'écran
```python
# Capturer et extraire le texte d'une zone (100,100) à (300,200)
text = recup_text(100, 100, 300, 200, font='fra')  # Français
print(f"Texte extrait: {text}")
```

## ⚠️ Considérations Importantes

### Sécurité
- Ces fonctions peuvent interagir avec n'importe quelle application
- Utilisez uniquement sur vos propres systèmes
- Respectez les politiques de sécurité de votre organisation

### Système d'Exploitation
- **Compatible** : Windows uniquement
- **Prérequis** : Droits d'administration pour certaines fonctions
- **API utilisées** : Win32 API, Windows GUI

### Performance
- `recup_text()` crée un fichier temporaire `capture.png`
- Les opérations OCR peuvent être lentes sur de grandes zones
- Testez les performances avant utilisation en production

## 🔧 Personnalisation

### Modification du chemin Tesseract
```python
# Dans la fonction recup_text()
pytesseract.pytesseract.tesseract_cmd = r'VOTRE_CHEMIN\tesseract.exe'
```

### Ajout de nouvelles touches
```python
def press_F2(handle):
    win32gui.SendMessage(handle, win32con.WM_KEYDOWN, win32con.VK_F2, 0)
    win32gui.SendMessage(handle, win32con.WM_KEYUP, win32con.VK_F2, 0)
```

### Traitement d'image avancé
```python
# Modifier dans recup_text() pour améliorer l'OCR
image = cv2.GaussianBlur(image, (5, 5), 0)  # Flou gaussien
```

## 🐛 Dépannage

### Erreurs communes

**ImportError: No module named 'win32gui'**
```bash
pip install pywin32
```

**TesseractNotFoundError**
- Vérifier l'installation de Tesseract
- Modifier le chemin dans `pytesseract.pytesseract.tesseract_cmd`

**Handle invalide**
- Les handles de fenêtre changent à chaque redémarrage
- Toujours récupérer les handles dynamiquement

### Performance OCR
- Utiliser des zones plus petites pour l'extraction de texte
- Préprocesser l'image pour améliorer la reconnaissance
- Choisir la langue appropriée (`font` parameter)

## 📝 Notes d'Utilisation

- Testez toujours sur des applications non-critiques d'abord
- Les coordonnées sont relatives à la fenêtre pour les clics
- Les coordonnées sont absolues à l'écran pour l'OCR
- Sauvegardez vos données importantes avant utilisation

## 🤝 Contribution

N'hésitez pas à proposer des améliorations, corrections de bugs ou nouvelles fonctionnalités via les issues et pull requests.

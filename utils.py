import pyautogui
import ctypes
import time
import win32gui
import win32con
from win32api import *
import mouse
import win32api
import win32con
import time
import pytesseract
import cv2


def is_caps_lock_on():
    """Retourne True si la touche Verr Maj (Caps Lock) est activée, sinon False."""
    key_state = ctypes.windll.user32.GetKeyState(0x14)
    return key_state & 1 != 0


def is_scroll_lock_on():
    """Retourne True si la touche Arrêt Défil (Scroll Lock) est activée, sinon False."""
    key_state = ctypes.windll.user32.GetKeyState(0x91)
    return key_state & 1 != 0


def clickRight_pixel(handle, x, y):
    """
    Simule un clic droit à la position (x, y) d'une fenêtre donnée.

    Args:
        handle (int): Handle (identifiant) de la fenêtre.
        x (int): Coordonnée X.
        y (int): Coordonnée Y.
    """
    param = MAKELONG(x, y)
    win32gui.SendMessage(handle, win32con.WM_RBUTTONDOWN, win32con.MK_RBUTTON, param)
    win32gui.SendMessage(handle, win32con.WM_RBUTTONUP, None, param)


def clickLeft_pixel(handle, x, y):
    """
    Simule un clic gauche à la position (x, y) d'une fenêtre donnée.

    Args:
        handle (int): Handle (identifiant) de la fenêtre.
        x (int): Coordonnée X.
        y (int): Coordonnée Y.
    """
    param = MAKELONG(x, y)
    win32gui.SendMessage(handle, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, param)
    win32gui.SendMessage(handle, win32con.WM_LBUTTONUP, None, param)


def press_F1(handle):
    """Envoie un appui sur la touche F1 à une fenêtre spécifique."""
    win32gui.SendMessage(handle, win32con.WM_KEYDOWN, win32con.VK_F1, 0)
    win32gui.SendMessage(handle, win32con.WM_KEYUP, win32con.VK_F1, 0)


def get_all_window_titles():
    """
    Récupère les titres de toutes les fenêtres visibles.

    Returns:
        dict: Dictionnaire {handle: titre_fenetre}.
    """

    def callback(hwnd, window_titles):
        if win32gui.IsWindowVisible(hwnd):
            window_title = win32gui.GetWindowText(hwnd)
            if window_title:
                window_titles[hwnd] = window_title

    window_titles = {}
    win32gui.EnumWindows(callback, window_titles)
    return window_titles


def recup_color_pixel(handle, x, y):
    """
    Récupère la couleur d'un pixel dans une fenêtre donnée.

    Args:
        handle (int): Handle de la fenêtre.
        x (int): Coordonnée X.
        y (int): Coordonnée Y.

    Returns:
        str: Couleur en format hexadécimal (#rrggbb).
    """
    windowdc = win32gui.GetDC(handle)
    b = win32gui.GetPixel(windowdc, x, y)
    r = b & 0xFF
    g = (b >> 8) & 0xFF
    b = (b >> 16) & 0xFF
    return '#{0:02x}{1:02x}{2:02x}'.format(r, g, b)


def recup_text(x1, y1, x2, y2, font='eng'):
    """
    Capture une zone de l'écran et extrait le texte avec Tesseract OCR.

    Args:
        x1 (int): Coin supérieur gauche (X).
        y1 (int): Coin supérieur gauche (Y).
        x2 (int): Coin inférieur droit (X).
        y2 (int): Coin inférieur droit (Y).
        font (str, optional): Langue du modèle Tesseract. Par défaut 'eng'.

    Returns:
        str: Texte extrait de l'image.
    """
    # Spécifiez le chemin d'accès à Tesseract
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

    screenshot = pyautogui.screenshot(region=(x1, y1, x2 - x1, y2 - y1))
    screenshot.save('capture.png')
    image = cv2.imread('capture.png')

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binary_image = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    processed_image = cv2.morphologyEx(binary_image, cv2.MORPH_CLOSE, kernel)

    extracted_text = pytesseract.image_to_string(processed_image, lang=font)
    print(extracted_text)
    return extracted_text

from pynput import mouse
import pyautogui
import time
import cv2
import webcolors
import os

def pressionar(x, y, button, pressed):
    # Verifica se foi pressionado o botao direito
    if pressed and button == mouse.Button.right:
        try:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"Voce pressinou o mouse nas posiçoes: X: {x} e Y: {y}")
            # Cria uma area de imagem e a salva depois
            area = (int(x), int(y), 1, 1)
            printar = pyautogui.screenshot(region=area)

            # Armazena o nome da imagem e a salva
            img_name = f"print_{int(time.time())}.png"
            printar.save(img_name)

            # Carrega a imagem
            img = cv2.imread(img_name)

            # Pega o Valor em hexadecimal, convertendo de BGR para RGB
            b, g, r = img[0, 0]
            hex_color = f"#{r:02x}{g:02x}{b:02x}"
            # Converte para HSV
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

            # Printa o nome da cor
            print(f'A cor no lugar pressionado é em: \n RGB: {r}, {g}, {b} \n Hexadecimal: {hex_color} \n HSV: {hsv.flatten()}')
            # Deleta o arquivo da imagem
            if os.path.exists(img_name):
                    os.remove(img_name)
        except Exception as e:
            print(f"Erro: {e}")

# Atualizacao constante do click
with mouse.Listener(on_click=pressionar) as listener:
    listener.join()
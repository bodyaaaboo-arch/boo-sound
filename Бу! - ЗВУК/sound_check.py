import tkinter as tk
from tkinter import messagebox
import winsound
import os
import sys

# 1. ОБЯЗАТЕЛЬНАЯ функция для работы EXE
def resource_path(relative_path):
    """ Получает абсолютный путь к ресурсам (нужно для PyInstaller) """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def play_custom_sound():
    try:
        # 2. Исправлено расширение на .wav (как в твоей папке)
        sound_path = resource_path("22bb85962ac2dc6.wav")
        winsound.PlaySound(sound_path, winsound.SND_FILENAME)
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось воспроизвести файл: {e}")

# Настройка окна
root = tk.Tk()
root.title("Тестер")
root.geometry("350x250")
root.configure(bg="#f0f0f0")

# 3. Установка иконки окна (имя должно совпадать с файлом в папке)
try:
    root.iconbitmap(resource_path("BooSoundLogo.ico"))
except:
    pass 

label = tk.Label(
    root, 
    text="Проверка динамиков", 
    font=("Arial", 14), 
    bg="#f0f0f0"
)
label.pack(pady=20)

play_button = tk.Button(
    root, 
    text="▶ ВОСПРОИЗВЕСТИ", 
    command=play_custom_sound,
    bg="#0078D7", 
    fg="white",
    font=("Segoe UI", 12, "bold"),
    width=20,
    height=2
)
play_button.pack(expand=True)

root.mainloop()
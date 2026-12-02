import tkinter as tk
import winsound
import threading

# from googletrans import Translator
from homescreen1 import mainmenu
from mapscreen1 import mapscreen
from parkingkeyboard import parkingkeyboard1
from search import search1


class kioskApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Trafford Center Kiosk")
        self.root.geometry("1920x1080")
        self.current_screen = None
        self.font_size = 35
        self.show_home()

    def translate_ui(self, lang_code):
        self.current_language = lang_code
        if self.current_screen:
            self.current_screen.update_langauge(lang_code, self.translator)

    # def on_french_language_click(self):
    #     self.translate_ui("fr")

    # def on_english_language_click(self):
    #     self.translate_ui("en")

    # def on_japanese_language_click(self):
    #     self.translate_ui("ja")

    # def on_spanish_language_click(self):
    #     self.translate_ui("es")

    # def on_german_language_click(self):
    #     self.translate_ui("de")

    
    

    def show_home(self):
        self.switch_to(mainmenu)

    def show_parking(self):
        self.switch_to(parkingkeyboard1)

    def show_map(self):
        self.switch_to(mapscreen)

    def show_search(self):
        self.switch_to(search1)

    def switch_to(self, screenClass):
        if self.current_screen is not None:
            self.current_screen.frame.destroy()
        self.current_screen = screenClass(self.root,self)
        self.apply_font_to_screen()
    
    def update_font_sizes(self, delta):
        self.font_size = max(15, min(60, self.font_size + delta))
        self.apply_font_to_screen()

    def apply_font_to_screen(self):

        def update_widgets(parents):
            for widget in parents.winfo_children():
                if isinstance(widget, tk.Button):
                    widget.config(font=("Arial", self.font_size))
                update_widgets(widget)

        update_widgets(self.root)

    #speech_text
    # def on_speech_text_click(self):
    #     self.speech_status("Listening...")
    #     Thread = threading.Thread(target=self.listen_and_process)
    #     Thread.daemon = True
    #     Thread.start()

    # def listen_and_process(self):
    #     recognizer = sr .Recognizer()
    #     with sr.Microphone() as spource:
    #         recognizer.adjust_for_ambient_noise(source, duration=1)
    #         try:
    #             audio = recognizer.listen(source, timeout=5)
    #             text = recognizer.recognizer_google(audio)
    #             self.root.after(0, lambda: self.handle_speech_result(text))
    #         except sr.WiatTimeoutError:
    #             self.root.after(0, lambda: self.speech_status("No speech deteted."))
    #         except sr.UnknownValueError:
    #             self.root.after(0,lambda: self.speech_status("Could not understand audio."))
    #         except sr.RequestError:
    #             self.root.after(0, lambda: self.speech_status("Network error."))

    # def handle_speech_result(self, text):
    #     text_lower = text.lower()
    #     self.speach_status(F'Heard: "{text}"')

    #     if "home" in text_lower:
    #         self.show_home()
    #     elif "map" in text_lower:
    #         self.show_map()
    #     elif "parking" in text_lower:
    #         self.show_parking()
    #     elif "search" in text_lower:
    #         self.show_search()
    #     else:
    #         self.speech_status(f'Not Recognised: "{text}"')

    # def speech_status(self, message):
    #     if hasattr(self, "_speech_label"):
    #         self._speech_label = tk.Label(
    #             self.root,
    #             text=message,
    #             font=("Arial", 20),
    #             bg="black"
    #         )
    #         self._speech_label.place(x=1400, y=950, width=450, height=40)

    def on_click(self):
        winsound.Beep(800, 80)


if __name__ == "__main__":
    root = tk.Tk()
    app = kioskApp(root)
    root.mainloop()
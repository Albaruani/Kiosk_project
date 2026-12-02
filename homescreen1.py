
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import base64
from io import BytesIO
from PIL import Image, ImageTk
from tkinter import messagebox

class mainmenu:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.root.title("home_screen_1")
        self.root.geometry("1920x1080")
        self.root.resizable(True, True)
        
        # Initialize variables
        
        # Create widgets
        self._create_widgets()
    
    def _create_widgets(self):
        self.frame = tk.Frame(self.root, width = 1920, height = 1080)
        self.frame.place(x=0, y=0)

    # def update_language(self, lang_code, translator):
    #     for widget in self.root.winfo_children():
    #         if isinstance(widget, tk.Button) or isinstance(widget, tk.Label):
    #             orginal_text = widget.cget("text")
    #         if original_text:
    #             translated = translated.translate(original_text, dest=lang_code)
    #             widget.config(text=translated)
        
        # logo_main_page
        # Load image for logo_main_page
        self.logo_main_page_photo = tk.PhotoImage(file="assets/logo.png")
        self.logo_main_page = tk.Label(
            self.root,
            image=self.logo_main_page_photo,
        )
        self.logo_main_page.image = self.logo_main_page_photo  # Keep reference
        self.logo_main_page.place(x=270, y=0, width=1070, height=60)
        
        # search_page_button
        self.search_page_button = tk.Button(
            self.root,
            text="Search Button",
            font=("Arial", 35),
            command=self.on_search_page_button_click
        )
        self.search_page_button.place(x=40, y=140, width=1340, height=60)
        
        # feedback_page
        self.feedback_page = tk.Button(
            self.root,
            text="Feedback",
            font=("Arial", 35),
            command=self.on_feedback_page_click
        )
        self.feedback_page.place(x=30, y=960, width=650, height=80)
        
        # offers_page
        self.offers_page = tk.Button(
            self.root,
            text="Offers",
            font=("Arial", 35),
            command=self.on_offers_page_click
        )
        self.offers_page.place(x=40, y=280, width=180, height=80)
        
        # help_page
        self.help_page = tk.Button(
            self.root,
            text="Help",
            font=("Arial", 35),
            command=self.on_help_page_click
        )
        self.help_page.place(x=250, y=820, width=180, height=80)
        
        # map_page
        self.map_page= tk.Button(
            self.root,
            text="Map",
            font=("Arial", 35),
            command=self.on_map_click
        )
        self.map_page.place(x=500, y=660, width=180, height=80)
        
        # banks_page
        self.banks_page = tk.Button(
            self.root,
            text="Banks",
            font=("Arial", 35),
            command=self.on_banks_page_click
        )
        self.banks_page.place(x=40, y=660, width=180, height=80)
        
        # parking_page
        self.parking_page = tk.Button(
            self.root,
            text="Parking",
            font=("Arial", 35),
            command=self.on_parking_page_click
        )
        self.parking_page.place(x=500, y=460, width=180, height=80)
        
        # events_page
        self.events_page = tk.Button(
            self.root,
            text="Events",
            font=("Arial", 35),
            command=self.on_events_page_click
        )
        self.events_page.place(x=40, y=460, width=180, height=80)
        
        # stores_page
        self.stores_page = tk.Button(
            self.root,
            text="Stores",
            font=("Arial", 35),
            command=self.on_stores_page_click
        )
        self.stores_page.place(x=500, y=280, width=180, height=80)
        
        # trafford_image
        # Load image for trafford_image
        self.trafford_image_photo = tk.PhotoImage(file="assets/middle.png")
        self.trafford_image = tk.Label(
            self.root,
            image=self.trafford_image_photo,
        )
        self.trafford_image.image = self.trafford_image_photo  # Keep reference
        self.trafford_image.place(x=810, y=280, width=570, height=610)
        
        # frame_1
        self.frame_1 = tk.Frame(
            self.root,
            bg="#f3f4f6",
            relief="groove",
            bd=1
        )
        self.frame_1.place(x=1620, y=20, width=260, height=1010)
        
        # zoom_out
        self.zoom_out = tk.Button(

            self.root,
            text="Zoom Out",
            font=("Arial", 35),
            command=self.on_zoom_out_click
        )
        self.zoom_out.place(x=1210, y=960, width=180, height=80)
        
        # zoom_in
        self.zoom_in = tk.Button(
            self.root,
            text="Zoom In",
            font=("Arial", 35),
            command=self.on_zoom_in_click
        )
        self.zoom_in.place(x=810, y=960, width=170, height=80)
        
        # french_language
        self.french_language = tk.Button(
            self.root,
            text="French",
            font=("Arial", 35),
            # command=self.on_french_language_click
        )
        self.french_language.place(x=1630, y=140, width=230, height=60)
        
        # speach_text
        self.speech_text = tk.Button(
            self.root,
            text="Speech Text",
            font=("Arial", 35),
            # command=self.app.on_speech_text_click
        )
        self.speech_text.place(x=1630, y=880, width=230, height=60)
        
        # voice_input
        self.voice_input = tk.Button(
            self.root,
            text="Voice Input",
            font=("Arial", 35),
            # command=self.on_voice_input_click
        )
        self.voice_input.place(x=1630, y=760, width=230, height=60)
        
        # japanese_language
        self.japanese_language = tk.Button(
            self.root,
            text="Japanese",
            font=("Arial", 35),
            # command=self.on_japanese_language_click
        )
        self.japanese_language.place(x=1630, y=470, width=230, height=60)
        
        # english_language
        self.english_language = tk.Button(
            self.root,
            text="English",
            font=("Arial", 35),
            # command=self.on_english_language_click
        )
        self.english_language.place(x=1630, y=40, width=240, height=60)
        
        # spanish_language
        self.spanish_language = tk.Button(
            self.root,
            text="Spanish",
            font=("Arial", 35),
            # command=self.on_spanish_language_click
        )
        self.spanish_language.place(x=1630, y=360, width=230, height=60)
        
        # german_language
        self.german_language = tk.Button(
            self.root,
            text="German",
            font=("Arial", 35),
            # command=self.on_german_language_click
        )
        self.german_language.place(x=1630, y=240, width=230, height=60)
    
    # ==========================================
    # Event Handlers - Implement your logic here
    # ==========================================
    
    def on_search_page_button_click(self):
        self.app.show_search()
        self.app.on_click()
        pass
    
    def on_feedback_page_click(self):
        messagebox.showinfo("for help", "Thank you for your feedback")
        self.app.on_click()
    
    def on_offers_page_click(self):
        messagebox.showinfo("for help", "Discover exclusive deals and prootions")
        self.app.on_click()
        pass
    
    def on_help_page_click(self):
        messagebox.showinfo("for help", "please reach service out for on this number 191")
        self.app.on_click()
        pass
    
    def on_map_click(self):
        self.app.show_map()
        self.app.on_click()
        pass
    
    def on_banks_page_click(self):

        messagebox.showinfo("for help", "Access convenient banking")
        self.app.on_click()
        pass
    
    def on_parking_page_click(self):
        self.app.show_parking()
        self.app.on_click()
        pass
    
    def on_events_page_click(self):
        messagebox.showinfo("for help", "join us for a day of games, activities, and entertianment for all ages")
        self.app.on_click()
        pass
    
    def on_stores_page_click(self):
        messagebox.showinfo("for help", "Explore our wide selection of shops")
        self.app.on_click()
        pass
    
    def on_zoom_out_click(self):
        self.app.update_font_sizes(-5)
        self.app.on_click()
        pass
        

    def on_zoom_in_click(self):
        self.app.update_font_sizes(+5)
        self.app.on_click()
        pass
        
    
    # def on_french_language_click(self):
    #     self.translate_ui("fr")
    #     self.app.on_click()
    #     pass
    
    def on_speach_text_click(self):
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_voice_input_click(self):
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_japanese_language_click(self):
    #     self.translate_ui("ja")
        messagebox.showinfo("for help", "Japanese Language Accessibility")
        self.app.on_click()
        pass
    
    def on_english_language_click(self):
    #     self.translate_ui("en")
        messagebox.showinfo("for help", "English Language Accessibility")
        self.app.on_click()
        pass
    
    def on_spanish_language_click(self):
    #     self.translate_ui("es")
        messagebox.showinfo("for help", "Spanish Language Accessibility")
        self.app.on_click()
        pass
    
    def on_german_language_click(self):
    #     self.translate_ui("de")
        messagebox.showinfo("for help", "German Language Accessibility")
        self.app.on_click()
        pass

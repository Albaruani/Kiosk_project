import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import base64
from io import BytesIO
from PIL import Image, ImageTk


class mapscreen:
    def __init__(self, root,app):
        self.root = root
        self.app = app
        self.root.title("map_screen1")
        self.root.geometry("1920x1080")
        self.root.resizable(True, True)

        
        # Initialize variables
        self.map_scale = 1.0
        self.map_offset_x = 0.0
        self.map_offset_y = 0.0
        self.map_image = None

        self.drag_start_x = 0
        self.drag_start_y = 0

        self.you_are_here = (800, 600)
        # Create widgets
        self._create_widgets()
    
    def _create_widgets(self):
        self.frame = tk.Frame(self.root, width = 1920, height = 1080)
        self.frame.place(x=0, y=0)
        # logo_map
        # Load image for logo_map
        self.logo_map_photo = tk.PhotoImage(file="assets/logo.png")
        self.logo_map = tk.Label(
            self.root,
            image=self.logo_map_photo,
        )
    
    # def update_language(self, lang_code, translator):
    #     for widget in self.root.winfo_children():
    #         if isinstance(widget, tk.Button) or isinstance(widget, tk.Label):
    #             orginal_text = widget.cget("text")
    #         if original_text:
    #             translated = translated.translate(original_text, dest=lang_code)
    #             widget.config(text=translated)
        
        self.logo_map.image = self.logo_map_photo  # Keep reference
        self.logo_map.place(x=540, y=0, width=1020, height=80)
        
        # back_to_menu_map
        self.back_to_menu_map = tk.Button(
            self.root,
            text="Back to menu",
            font=("Arial", 35),
            command=self.on_back_to_menu_map_click
        )
        self.back_to_menu_map.place(x=0, y=0, width=300, height=100)
        
        # map_image
        # Load image for map_image
        self.map_image_photo = tk.PhotoImage(file="assets/mapcurrent.png")
        self.map_image = tk.Label(
             self.root,
            image=self.map_image_photo,
        )
        self.map_image.image = self.map_image_photo  # Keep reference
        self.map_image.place(x=340, y=290, width=1220, height=570)
        

        self.map_image = tk.PhotoImage(file="assets/mapcurrent.png")
        self.map_ing_w = self.map_image.width()
        self.map_ing_h = self.map_image.height()

        self.map_scale = 1650 / self.map_img_w
        self.map_canvas = tk.canvas(
        self.frame,
        width=1650, height=350,
        bg="#2d2d2d",
        highlightthickness=0,
        cursor="hand2"
        )
        self.map.canvas.palce(x=50, y=40, width=1660, height=1020)





        # map_recentre
        self.map_recentre = tk.Button(
            self.root,
            text="Map Recentre",
            font=("Arial", 35),
            command=self.on_map_recentre_click
        )
        self.map_recentre.place(x=40, y=900, width=310, height=100)
        
        # search_map
        self.search_map = tk.Button(
            self.root,
            text="Search",
            font=("Arial", 35),
            command=self.on_search_map_click
        )
        self.search_map.place(x=340, y=180, width=1230, height=60)
        
        # cursor
        self.cursor = tk.Button(
            self.root,
            text="Cursor",
            font=("Arial", 35),
            command=self.on_cursor_click
        )
        self.cursor.place(x=60, y=280, width=160, height=90)
        
        # zoom_out
        self.zoom_out = tk.Button(
            self.root,
            text="Zoom Out",
            font=("Arial", 35),
            command=self.on_zoom_out_click
        )
        self.zoom_out.place(x=1640, y=960, width=210, height=80)
        
        # zoom_in
        self.zoom_in = tk.Button(
            self.root,
            text="Zoom In",
            font=("Arial", 35),
            command=self.on_zoom_in_click
        )
        self.zoom_in.place(x=1290, y=960, width=210, height=80)


        self.map_canvas.bind("{ButtonPress-1}, self.on_map_drag_start")
        self.map_canvas.bind("[B1.Motion]", self.on_map_drag_move)
        

        self.draw_map()
    
    # ==========================================
    # Event Handlers - Implement your logic here
    # ==========================================
    def draw_map(self):
        self.map_canvas.delete("all")

        new_w = max(1, int(self.map_img_w * self.map_scale))
        new_w = max(1, int(self.map_img_h * self.map_scale))

        resized = self.map_image.resized((new_w, newh), image.LANCZOS)

        self.map_photo = imageTk.PhotoImage(resized)

        self.map_canvas.create_image(
            int(self.map_offset_x),
            int(self.map_offset_y),
            anchor="nw",
            image=self.map_photo
        )


        def draw_pin(self):
            MAP_W = 1650
            MAP_H = 1020

            img_x, img_y = self.you_are_here

            cx = img_x * self.map_scale + self.map_offset_x
            cy = img_y * self.map_scale + self.map_offset_y

            if not (0 <= cx <= MAP_W and 0 <= cy <= MAP_H):
                return

            r=20
            self.map_canvas.create_oval(
                cx - r + 4, cy - r + 4,
                cx + r + 4, cy + r + 4,
                fill="#2d2d2d", outline=""  
            )
            self.map_canvas.create_oval(
                cx - r, cy - r, cx + r, cy + r,
                fill="#2d2d2d",
                width=4   
            )
            self.map_canvas.create_text(
                cx - 5, cy - 5, cx + 5, cy + 5,
                fill="white", outline=""
            )
            self.map_canvas.create_text(
                cx, cy - r - 8,
                text="you are here",
                fill="white",
                font=("Arial", 11, "bold"),
                anchor='s'
            )

            self.draw_pin()


        def on_map_drag_start(self, event):
            self.drag_start_x = event.X
            self.drag_start_y = event.y
        def on_map_drag_move(self, event):
            dx = event.x - self.drag_start_x
            dy = event.y - self.drag_start_y
            self.drag_start_x = event.X
            self.drag_start_y = event.y

            self.map_offset_x += dx
            self.map_offset_y += dy#
            self.draw_map

        def map_zoom(self, factor, pivot_cx, pivot_cy):
            new_scale = self.map * factor
            new_scale = max(0.3, min(5.0, new_scaler))

            img_pivot_x = (pivot_cx - self.map_offset_x) / sel.map_scale
            img_pivot_y = (pivot_cy - self.map_offset_y) / sel.map_scale

            self.map_offset_x = pivot_cx - img_pivot_x * new_scale
            self.mmap_offset_y = pivot_cy = img_pivot_y * new_scale
            self.map_sale = new_scale

            self.draw()

        def on_zoomin_click(self):
            MAP_W = 1650
            MAP_H = 350
            self.map_zoom(1.3, MAP_W / 2, MAP_H / 2)

        def on_zoomin_click(self):
            MAP_W = 1650
            MAP_H = 350
            self.map_zoom(1 / 1.3, MAP_W / 2, MAP_H / 2)




    def on_back_to_menu_map_click(self):
        self.app.show_home()
        pass
    
    def on_map_recentre_click(self):
        messagebox.showinfo("for help", "This is where you are, your current location")
        pass
    
    def on_search_map_click(self):
        """
        Handle on_search_map_click event
        TODO: Implement your logic here
        """
        pass
    
    def on_cursor_click(self):
        messagebox.showinfo("for help", "successful navigating")
        pass
    
    def on_zoom_out_click(self):
        self.app.update_font_sizes(-5)
        pass
    
    def on_zoom_in_click(self):
        self.app.update_font_sizes(+5)
        pass
    




import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import base64
from io import BytesIO
from PIL import Image, ImageTk
from tkinter import messagebox

class parkingkeyboard1:
    def __init__(self, root, app):
        self.root = root
        self.root.title("Parking_keyboard")
        self.app = app
        self.root.geometry("1920x1080")
        self.root.resizable(True, True)
        
        # Initialize variables
        self.bay_status = {
            1: "Available",
            3: "Available",
            4: "Available",
            5: "Available",
            6: "Available",
            7: "Available",
            8:"Available",
            9: "Available",
            10: "Available",
            11: "Available",
            12: "Available",
        }
        
        # Create widgets
        self._create_widgets()
    
    def _create_widgets(self):
        self.frame = tk.Frame(self.root, width = 1920, height = 1080)
        self.frame.place(x=0, y=0)
        
        # logo_parking
        # Load image for logo_parking
        self.logo_parking_photo = tk.PhotoImage(file="assets/logo.png")
        self.logo_parking = tk.Label(
            self.root,
            image=self.logo_parking_photo,
        )
        self.logo_parking.image = self.logo_parking_photo  # Keep reference
        self.logo_parking.place(x=300, y=0, width=1180, height=60)
        
        # back_to_menu_parking
        self.back_to_menu_parking = tk.Button(
            self.root,
            text="Back_to_menu",
            font=("Arial", 35),
            command=self.on_back_to_menu_parking_click
        )
        self.back_to_menu_parking.place(x=0, y=0, width=240, height=60)
        
        # access_button_one
        self.access_button_one = tk.Button(
            self.root,
            text="Access1",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_access_button_one_click
        )
        self.access_button_one.place(x=40, y=120, width=160, height=120)
        
        # access_button_four
        self.access_button_four = tk.Button(
            self.root,
            text="Access4",
            bg="#f73b3b",
            font=("Arial", 35),
            command=self.on_access_button_four_click
        )
        self.access_button_four.place(x=820, y=120, width=150, height=120)
        
        # access_buton_3
        self.access_button_3 = tk.Button(
            self.root,
            text="Access3",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_access_buton_three_click
        )
        self.access_button_3.place(x=570, y=120, width=150, height=120)
        
        # access_button_two
        self.access_button_two = tk.Button(
            self.root,
            text="Access2",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_access_button_two_click
        )
        self.access_button_two.place(x=300, y=120, width=160, height=120)
        
        # access_button_five
        self.access_button_five = tk.Button(
            self.root,
            text="Access5",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_access_button_five_click
        )
        self.access_button_five.place(x=1110, y=120, width=150, height=120)
        
        # register_button
        self.register_button = tk.Button(
            self.root,
            text="Resgister",
            font=("Arial", 35),
            command=self.on_register_button_click
        )
        self.register_button.place(x=1580, y=110, width=160, height=550)
        
        # family_button_five
        self.family_button_five = tk.Button(
            self.root,
            text="Family5",
            bg="#f73b3b",
            font=("Arial", 35),
            command=self.on_family_button_five_click
        )
        self.family_button_five.place(x=1110, y=260, width=150, height=120)
        
        # family_button_four
        self.family_button_four = tk.Button(
            self.root,
            text="Family4",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_family_button_four_click
        )
        self.family_button_four.place(x=820, y=260, width=150, height=120)
        
        # family_family_three
        self.family_family_three = tk.Button(
            self.root,
            text="Family3",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_family_family_three_click
        )
        self.family_family_three.place(x=570, y=260, width=150, height=120)
        
        # family_button_two
        self.family_button_two = tk.Button(
            self.root,
            text="Family2",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_family_button_two_click
        )
        self.family_button_two.place(x=300, y=260, width=160, height=120)
        
        # family_access_one
        self.family_access_one = tk.Button(
            self.root,
            text="Family1",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_family_access_one_click
        )
        self.family_access_one.place(x=40, y=250, width=160, height=120)
        
        # normal_button_five
        self.normal_button_five = tk.Button(
            self.root,
            text="Normal5",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_normal_button_five_click
        )
        self.normal_button_five.place(x=1110, y=400, width=150, height=120)
        
        # normal_button_four
        self.normal_button_four = tk.Button(
            self.root,
            text="Normal4",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_normal_button_four_click
        )
        self.normal_button_four.place(x=820, y=400, width=150, height=120)
        
        # normal_button_three
        self.normal_button_three = tk.Button(
            self.root,
            text="Normal3",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_normal_button_three_click
        )
        self.normal_button_three.place(x=570, y=400, width=150, height=120)
        
        # normal_button_two
        self.normal_button_two = tk.Button(
            self.root,
            text="Normal2",
            bg="#f73b3b",
            font=("Arial", 35),
            command=self.on_normal_button_two_click
        )
        self.normal_button_two.place(x=300, y=400, width=160, height=120)
        
        # normal_button_one
        self.normal_button_one = tk.Button(
            self.root,
            text="Normal1",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_normal_button_one_click
        )
        self.normal_button_one.place(x=40, y=390, width=160, height=120)
        
        # bike_button_five
        self.bike_button_five = tk.Button(
            self.root,
            text="Bike5",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_bike_button_five_click
        )
        self.bike_button_five.place(x=1110, y=540, width=150, height=120)
        
        # bike_button_four
        self.bike_button_four = tk.Button(
            self.root,
            text="Bike4",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_bike_button_four_click
        )
        self.bike_button_four.place(x=820, y=540, width=150, height=120)
        
        # bike_button_three
        self.bike_button_three = tk.Button(
            self.root,
            text="Bike3",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_bike_button_three_click
        )
        self.bike_button_three.place(x=570, y=540, width=150, height=120)
        
        # bike_button_two
        self.bike_button_two = tk.Button(
            self.root,
            text="Bike2",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_bike_button_two_click
        )
        self.bike_button_two.place(x=300, y=540, width=160, height=120)
        
        # bike_button_one
        self.bike_button_one = tk.Button(
            self.root,
            text="Bike1",
            bg="#f73b3b",
            font=("Arial", 35),
            command=self.on_bike_button_one_click
        )
        self.bike_button_one.place(x=40, y=540, width=160, height=110)
        
        # scooter_scooter_four
        self.scooter_scooter_four = tk.Button(
            self.root,
            text="Scooter4",
            bg="#f73b3b",
            font=("Arial", 35),
            command=self.on_scooter_scooter_four_click
        )
        self.scooter_scooter_four.place(x=1330, y=540, width=150, height=120)
        
        # scooter_scooter_three
        self.scooter_scooter_three = tk.Button(
            self.root,
            text="Scooter3",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_scooter_scooter_three_click
        )
        self.scooter_scooter_three.place(x=1330, y=400, width=150, height=120)
        
        # scooter_button_two
        self.scooter_button_two = tk.Button(
            self.root,
            text="Scooter2",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_scooter_button_two_click
        )
        self.scooter_button_two.place(x=1330, y=260, width=150, height=120)
        
        # scooter_button_one
        self.scooter_button_one = tk.Button(
            self.root,
            text="Scooter1",
            bg="#5ac601",
            font=("Arial", 35),
            command=self.on_scooter_button_one_click
        )
        self.scooter_button_one.place(x=1330, y=120, width=150, height=120)
        
        # keyboard_frame
        self.keyboard_frame = tk.Frame(
            self.root,
            bg="#f3f4f6",
            relief="groove",
            bd=1
        )
        self.keyboard_frame.place(x=40, y=690, width=1680, height=350)
        
        # delete_button
        self.delete_button = tk.Button(
            self.root,
            text="delete",
            bg="#000000",
            font=("Arial", 35),
            command=self.on_delete_button_click
        )
        self.delete_button.place(x=1510, y=780, width=190, height=70)
        
        # I_button
        self.I_button = tk.Button(
            self.root,
            text="I",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_I_button_click
        )
        self.I_button.place(x=770, y=850, width=80, height=50)
        
        # u_button
        self.u_button = tk.Button(
            self.root,
            text="U",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_u_button_click
        )
        self.u_button.place(x=670, y=850, width=80, height=50)
        
        # y_button
        self.y_button = tk.Button(
            self.root,
            text="Y",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_y_button_click
        )
        self.y_button.place(x=570, y=850, width=80, height=50)
        
        # T_button
        self.T_button = tk.Button(
            self.root,
            text="T",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_T_button_click
        )
        self.T_button.place(x=470, y=850, width=80, height=50)
        
        # r_button
        self.r_button = tk.Button(
            self.root,
            text="R",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_r_button_click
        )
        self.r_button.place(x=360, y=850, width=80, height=50)
        
        # e_button
        self.e_button = tk.Button(
            self.root,
            text="E",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_e_button_click
        )
        self.e_button.place(x=250, y=850, width=80, height=50)
        
        # w_button
        self.w_button = tk.Button(
            self.root,
            text="W",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_w_button_click
        )
        self.w_button.place(x=150, y=850, width=80, height=50)
        
        # C_buttton
        self.C_buttton = tk.Button(
            self.root,
            text="C",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_C_buttton_click
        )
        self.C_buttton.place(x=250, y=980, width=80, height=50)
        
        # X_button
        self.X_button = tk.Button(
            self.root,
            text="X",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_X_button_click
        )
        self.X_button.place(x=150, y=980, width=80, height=50)
        
        # Z_button
        self.Z_button = tk.Button(
            self.root,
            text="Z",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_Z_button_click
        )
        self.Z_button.place(x=60, y=980, width=70, height=50)
        
        # n_button
        self.n_button = tk.Button(
            self.root,
            text="N",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_n_button_click
        )
        self.n_button.place(x=570, y=980, width=80, height=50)
        
        # H_button
        self.H_button = tk.Button(
            self.root,
            text="H",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_H_button_click
        )
        self.H_button.place(x=570, y=910, width=80, height=50)
        
        # G_button
        self.G_button = tk.Button(
            self.root,
            text="G",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_G_button_click
        )
        self.G_button.place(x=470, y=910, width=80, height=50)
        
        # B_button
        self.B_button = tk.Button(
            self.root,
            text="B",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_B_button_click
        )
        self.B_button.place(x=470, y=980, width=80, height=50)
        
        # F_button
        self.F_button = tk.Button(
            self.root,
            text="F",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_F_button_click
        )
        self.F_button.place(x=360, y=910, width=80, height=50)
        
        # V_button
        self.V_button = tk.Button(
            self.root,
            text="V",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_V_button_click
        )
        self.V_button.place(x=360, y=980, width=80, height=50)
        
        # D_button
        self.D_button = tk.Button(
            self.root,
            text="D",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_D_button_click
        )
        self.D_button.place(x=250, y=910, width=80, height=50)
        
        # S_button
        self.S_button = tk.Button(
            self.root,
            text="S",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_S_button_click
        )
        self.S_button.place(x=150, y=910, width=80, height=50)
        
        # a_button
        self.a_button = tk.Button(
            self.root,
            text="A",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_a_button_click
        )
        self.a_button.place(x=60, y=910, width=70, height=50)
        
        # K_button
        self.K_button = tk.Button(
            self.root,
            text="K",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_K_button_click
        )
        self.K_button.place(x=770, y=910, width=90, height=50)
        
        # M_button
        self.M_button = tk.Button(
            self.root,
            text="M",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_M_button_click
        )
        self.M_button.place(x=670, y=980, width=80, height=50)
        
        # j_button
        self.j_button = tk.Button(
            self.root,
            text="J",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_j_button_click
        )
        self.j_button.place(x=670, y=910, width=80, height=50)
        
        # atsymbol_button
        self.atsymbol_button = tk.Button(
            self.root,
            text="@",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_atsymbol_button_click
        )
        self.atsymbol_button.place(x=770, y=980, width=90, height=50)
        
        # L_button
        self.L_button = tk.Button(
            self.root,
            text="L",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_L_button_click
        )
        self.L_button.place(x=880, y=910, width=80, height=50)
        
        # capslock_button
        self.capslock_button = tk.Button(
            self.root,
            text="capslock",
            bg="#000000",
            font=("Arial", 35),
            command=self.on_capslock_button_click
        )
        self.capslock_button.place(x=1250, y=780, width=190, height=70)
        
        # backspace_button
        self.backspace_button = tk.Button(
            self.root,
            text="backspace",
            bg="#000000",
            font=("Arial", 35),
            command=self.on_backspace_button_click
        )
        self.backspace_button.place(x=1250, y=900, width=190, height=80)
        
        # enter_button
        self.enter_button = tk.Button(
            self.root,
            text="enter",
            bg="#000000",
            font=("Arial", 35),
            command=self.on_enter_button_click
        )
        self.enter_button.place(x=1520, y=900, width=180, height=80)
        
        # Q_button
        self.Q_button = tk.Button(
            self.root,
            text="Q",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_Q_button_click
        )
        self.Q_button.place(x=60, y=850, width=70, height=50)
        
        # o_button
        self.o_button = tk.Button(
            self.root,
            text="O",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_o_button_click
        )
        self.o_button.place(x=880, y=850, width=80, height=50)
        
        # nine_button
        self.nine_button = tk.Button(
            self.root,
            text="9",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_nine_button_click
        )
        self.nine_button.place(x=980, y=780, width=80, height=50)
        
        # eight_button
        self.eight_button = tk.Button(
            self.root,
            text="8",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_eight_button_click
        )
        self.eight_button.place(x=880, y=780, width=80, height=50)
        
        # seven_button
        self.seven_button = tk.Button(
            self.root,
            text="7",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_seven_button_click
        )
        self.seven_button.place(x=770, y=780, width=80, height=50)
        
        # six_button
        self.six_button = tk.Button(
            self.root,
            text="6",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_six_button_click
        )
        self.six_button.place(x=670, y=780, width=80, height=50)
        
        # five_button
        self.five_button = tk.Button(
            self.root,
            text="5",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_five_button_click
        )
        self.five_button.place(x=570, y=780, width=80, height=50)
        
        # four_button
        self.four_button = tk.Button(
            self.root,
            text="4",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_four_button_click
        )
        self.four_button.place(x=470, y=780, width=80, height=50)
        
        # three_button
        self.three_button = tk.Button(
            self.root,
            text="3",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_three_button_click
        )
        self.three_button.place(x=360, y=780, width=80, height=50)
        
        # two_button
        self.two_button = tk.Button(
            self.root,
            text="2",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_two_button_click
        )
        self.two_button.place(x=250, y=780, width=80, height=50)
        
        # one_button
        self.one_button = tk.Button(
            self.root,
            text="1",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_one_button_click
        )
        self.one_button.place(x=150, y=780, width=80, height=50)
        
        # enter_text_space
        self.enter_text_space = tk.Button(
            self.root,
            text="enter_text",
            bg="#dee4ed",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_enter_text_space_click
        )
        self.enter_text_space.place(x=60, y=710, width=1640, height=50)
        
        # zero_button
        self.zero_button = tk.Button(
            self.root,
            text="0",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_zero_button_click
        )
        self.zero_button.place(x=60, y=780, width=70, height=50)
        
        # dot_button
        self.dot_button = tk.Button(
            self.root,
            text="dot",
            bg="#f7fcfc",
            fg="#000000",
            font=("Arial", 35),
            command=self.on_dot_button_click
        )
        self.dot_button.place(x=880, y=980, width=80, height=50)

        self.entry_1 = tk.Entry(
        self.root,
        font=("Arial", 12),
        bg="#ffffff",
        fg="#000000"
         )
        self.entry_1.place(x=50, y=700, width=1650, height=60)
        self.entry_1.insert(0, "")  # Placeholder text
    
    # ==========================================
    # Event Handlers - Implement your logic here
    # ==========================================
    
    def on_key_click(self, character):
        if character == "delete":
            current_text = self.entry_1.get()
            self.entry_1.delete(0, tk.END)
            self.entry_1.insert(1, current_text[:1])
        else:
            self.entry_1.insert(tk.END, character)

    def on_back_to_menu_parking_click(self):
        self.app.show_home()
        self.app.on_click()
        pass
    
    def on_access_button_one_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_access_button_four_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable") 
        pass
    
    def on_access_buton_three_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_access_button_two_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_access_button_five_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_register_button_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Register your mean of transport")
        pass
    
    def on_family_button_five_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_family_button_four_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available") 
        pass
    
    def on_family_family_three_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_family_button_two_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_family_access_one_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_normal_button_five_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_normal_button_four_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_normal_button_three_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_normal_button_two_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_normal_button_one_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_bike_button_five_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_bike_button_four_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_bike_button_three_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_bike_button_two_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_bike_button_one_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_scooter_scooter_four_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Unvailable")
        pass
    
    def on_scooter_scooter_three_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_scooter_button_two_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_scooter_button_one_click(self):
        self.app.on_click()
        messagebox.showinfo("for help", "Available")
        pass
    
    def on_delete_button_click(self):
        self.app.on_click()
        self.on_key_click("delete")
        pass
    
    def on_I_button_click(self):
        self.app.on_click()
        self.on_key_click("I")
        pass
    
    def on_u_button_click(self):
        self.app.on_click()
        self.on_key_click("u")
        pass
    
    def on_y_button_click(self):
        self.app.on_click()
        self.on_key_click("Y")
        pass
    
    def on_T_button_click(self):
        self.on_key_click("T")
        pass
    
    def on_r_button_click(self):
        self.on_key_click("r")
        pass
    
    def on_e_button_click(self):
        self.on_key_click("e")
        pass
    
    def on_w_button_click(self):
        self.on_key_click("w")
        pass
    
    def on_C_buttton_click(self):
        self.on_key_click("C")
        pass
    
    def on_X_button_click(self):
        self.on_key_click("X")
        pass
    
    def on_Z_button_click(self):
        self.on_key_click("Z")
        pass
    
    def on_n_button_click(self):
        self.on_key_click("n")
        pass
    
    def on_H_button_click(self):
        self.on_key_click("H")
        pass
    
    def on_G_button_click(self):
        self.on_key_click("G")
        pass
    
    def on_B_button_click(self):
        self.on_key_click("B")
        pass
    
    def on_F_button_click(self):
        self.on_key_click("F")
        pass
    
    def on_V_button_click(self):
        self.on_key_click("V")
        pass
    
    def on_D_button_click(self):
        self.on_key_click("D")
        pass
    
    def on_S_button_click(self):
        self.on_key_click("S")
        pass
    
    def on_a_button_click(self):
        self.on_key_click("a")
        pass
    
    def on_K_button_click(self):
        self.on_key_click("K")
        pass
    
    def on_M_button_click(self):
        self.on_key_click("M")
        pass
    
    def on_j_button_click(self):
        self.on_key_click("j")
        pass
    
    def on_atsymbol_button_click(self):
        self.on_key_click("@")
        pass
    
    def on_L_button_click(self):
        self.on_key_click("L")
        pass
    
    def on_capslock_button_click(self):
        self.on_key_click("")
        pass
    
    def on_backspace_button_click(self):
        """
        Handle on_backspace_button_click event
        TODO: Implement your logic here
        """
        pass
    
    def on_enter_button_click(self):
        """
        Handle on_enter_button_click event
        TODO: Implement your logic here
        """
        pass
    
    def on_Q_button_click(self):
        self.on_key_click("Q")
        pass
    
    def on_o_button_click(self):
        self.on_key_click("o")
        pass
    
    def on_nine_button_click(self):
        self.on_key_click("9")
        pass
    
    def on_eight_button_click(self):
        self.on_key_click("8")
        pass
    
    def on_seven_button_click(self):
        self.on_key_click("7")
        pass
    
    def on_six_button_click(self):
        self.on_key_click("6")
        pass
    
    def on_five_button_click(self):
        self.on_key_click("5")
        pass
    
    def on_four_button_click(self):
        self.on_key_click("4")
        pass
    
    def on_three_button_click(self):
        self.on_key_click("3")
        pass
    
    def on_two_button_click(self):
        self.on_key_click("2")
        pass
    
    def on_one_button_click(self):
        self.on_key_click("1")
        pass
    
    def on_enter_text_space_click(self):
        """
        Handle on_enter_text_space_click event
        TODO: Implement your logic here
        """
        pass
    
    def on_zero_button_click(self):
        self.on_key_click("zero")
        pass
    
    def on_dot_button_click(self):
        self.on_key_click("dot")
        pass
    



import customtkinter
from tkcalendar import DateEntry
from tkinter import ttk

from database import save_movies, get_movies, create_table

# Appearance settings
scaling = 1.6
customtkinter.set_appearance_mode("system")  # "light", "dark" or "system"
customtkinter.set_default_color_theme("blue")  # "blue", "dark-blue", "green" or "gold"
customtkinter.set_widget_scaling(scaling)
customtkinter.set_window_scaling(scaling)


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        # Sets up the window's title, size and column stretching
        self.title("Movie Tracker")
        self.geometry("360x240")
        self.grid_columnconfigure(0, weight=1)

        # Text box for the movie name, pressing Enter submits it
        self.entry = customtkinter.CTkEntry(self, placeholder_text="Movie Name")
        self.entry.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.entry.bind("<Return>", self.submit_movie)

        # Checkbox for if this was a rewatch
        self.rewatch_checkbox = customtkinter.CTkCheckBox(self, text="Rewatch")
        self.rewatch_checkbox.grid(row=1, column=0, padx=20, pady=10, sticky="w")

        # Dropdown Menu for the rating
        self.rating_menu = customtkinter.CTkOptionMenu(self, values=["No Rating", "1", "2", "3", "4", "5"])
        self.rating_menu.set("No Rating")
        self.rating_menu.grid(row=1, column=0, padx=20, pady=10, sticky="e")
        
        self.setup_styles()

        # Date picker for the day the movie was watched
        self.date_entry = DateEntry(
            self,
            style="my.DateEntry",
            date_pattern="dd-mm-yyyy",
            font=("Arial", 14),
            background="darkblue",  # pop-up calendar's top bar
            foreground="white",     # pop-up calendar's header text
            borderwidth=2,
        )

        self.date_entry.grid(row=2, column=0, padx=int(20 * scaling), pady=int(10 * scaling), sticky="ew")
        
        # Button that submits the movie
        self.button = customtkinter.CTkButton(self, text="Enter", command = self.submit_movie)
        self.button.grid(row=3, column=0, padx=20, pady=10, sticky="ew")

        # Message area for results and errors (starts empty)
        self.label = customtkinter.CTkLabel(self, text="")
        self.label.grid(row=4, column=0, padx=20, pady=(10, 20))

    # Reads the movie name and shows it, or asks for one if empty
    def submit_movie(self, event=None):
        name = self.entry.get().strip()
        date = self.date_entry.get_date()
        is_rewatch = self.rewatch_checkbox.get()
        choice = self.rating_menu.get()

        if choice == "No Rating":
            rating = None
        else:
            rating = int(choice)

        if name:
            save_movies(name, date, is_rewatch, rating)
            self.label.configure(text=f"The movie name is {name}! \nWatched on {date.strftime('%d-%m-%Y')}!")
            self.entry.delete(0, "end")
            self.rewatch_checkbox.deselect()
            self.rating_menu.set("No Rating")
        else:
            self.label.configure(text="Please enter a movie name.")

    def setup_styles(self):
        # Style for the date box and its arrow
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "my.DateEntry",
            fieldbackground="#343638",
            background="#343638",
            foreground="white",
            arrowcolor="white",
        )

create_table()
app = App()
app.mainloop()
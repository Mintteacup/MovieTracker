import customtkinter
from tkcalendar import DateEntry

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

        # Date picker for the day the movie was watched
        self.date_entry = DateEntry(self, date_pattern = "dd-mm-yyyy")
        self.date_entry.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        
        # Button that submits the movie
        self.button = customtkinter.CTkButton(self, text="Enter", command = self.submit_movie)
        self.button.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        # Message area for results and errors (starts empty)
        self.label = customtkinter.CTkLabel(self, text="")
        self.label.grid(row=3, column=0, padx=20, pady=(10, 20))

    # Reads the movie name and shows it, or asks for one if empty
    def submit_movie(self, event=None):
        name = self.entry.get().strip()
        date = self.date_entry.get_date()
        if name:
            save_movies(name, date)
            self.label.configure(text=f"The movie name is {name}! \nWatched on {date}!")
        else:
            self.label.configure(text="Please enter a movie name.")

create_table()
app = App()
app.mainloop()
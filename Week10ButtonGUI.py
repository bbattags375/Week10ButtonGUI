# Import the tkinter library and give it the alias "tk"
# This library is used to create GUI applications (windows, buttons, etc.)
import tkinter as tk

# Import the messagebox module from tkinter
# messagebox is used to display popup dialog boxes (like alerts or messages)
from tkinter import messagebox


# Define a class named MyGUI (a blueprint for our GUI application)
class MyGUI:

    # Constructor method (runs automatically when an object is created)
    def __init__(self):
        # Create the main application window
        self.root = tk.Tk()

        # Set the title of the window (text shown at the top bar)
        self.root.title("My First GUI")

        # Create a button widget
        # self.root → place the button inside the main window
        # text → label displayed on the button
        # command → function to run when the button is clicked
        self.my_button = tk.Button(self.root, text="Click Me!", command=self.do_something)

        # Display the button in the window using the pack layout
        # padx adds horizontal spacing, pady adds vertical spacing
        self.my_button.pack(padx=20, pady=20)

    # Define a method that will run when the button is clicked
    def do_something(self):
        # messagebox.showinfo() displays a popup window (dialog box)
        # First argument → title of the popup window
        # Second argument → message shown inside the popup
        # This is commonly used to give feedback to the user
        messagebox.showinfo("Response", "Thanks for clicking the button.")


# This ensures the program runs only when this file is executed directly
if __name__ == "__main__":
    # Create an object (instance) of the MyGUI class
    # This automatically builds the window and button
    app = MyGUI()

    # Start the main event loop (keeps the window open)
    # The program waits here for user actions (like button clicks)
    # Without this line, the window would appear and close immediately
    app.root.mainloop()
import tkinter as tk
from tkinter import messagebox
from logic import fetch_game_reviews  # Import the logic

def search_game():
    game_name = entry_game_name.get().strip()
    if not game_name:
        messagebox.showwarning("Input Error", "Please enter a game name.")
        return

    result = fetch_game_reviews(game_name)  # Call the logic function
    text_result.config(state=tk.NORMAL)  # Enable the text widget to update
    text_result.delete(1.0, tk.END)  # Clear previous results
    text_result.insert(tk.END, result)  # Display new result
    text_result.config(state=tk.DISABLED)  # Disable text widget to make it read-only

# Set up the main window
window = tk.Tk()
window.title("Game Review Finder")
window.geometry("500x400")

# Create and place widgets
label_prompt = tk.Label(window, text="Enter Game Name:")
label_prompt.pack(pady=10)

entry_game_name = tk.Entry(window, width=40)
entry_game_name.pack(pady=10)

button_search = tk.Button(window, text="Search Reviews", command=search_game)
button_search.pack(pady=10)

text_result = tk.Text(window, height=10, width=50, wrap=tk.WORD, state=tk.DISABLED)
text_result.pack(pady=20)

# Run the Tkinter event loop
window.mainloop()


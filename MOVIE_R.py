import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- MOVIE DATABASE ---------------- #
movies = {
    "action": ["Mad Max: Fury Road", "John Wick", "Avengers: Endgame", "The Dark Knight"],
    "romance": ["The Notebook", "Titanic", "La La Land", "Pride & Prejudice"],
    "comedy": ["Superbad", "The Hangover", "Home Alone", "Mean Girls"],
    "thriller": ["Inception", "Shutter Island", "Gone Girl", "Se7en"],
    "fantasy": ["Harry Potter", "The Hobbit", "Doctor Strange", "Percy Jackson"]
}

# ---------------- LOGIC ---------------- #
def recommend():
    genre = genre_var.get().strip().lower()
    mood = mood_var.get().strip().lower()

    result = []

    # Genre recommendation
    if genre in movies:
        result += movies[genre]

    # Mood mapping
    mood_map = {
        "happy": "comedy",
        "sad": "romance",
        "excited": "action",
        "mysterious": "thriller"
    }

    if mood in mood_map:
        result += movies[mood_map[mood]]

    # Remove duplicates
    result = list(dict.fromkeys(result))

    # Show result
    if result:
        messagebox.showinfo("Your Movie Picks 🎬", "\n".join(result[:10]))
    else:
        messagebox.showwarning("Oops!", "No recommendations found 😅")


# ---------------- MAIN FUNCTION (IMPORTANT FOR SPYDER) ---------------- #
def run_app():
    global root, genre_var, mood_var

    root = tk.Tk()
    root.title("🎬 Movie Recommender")
    root.geometry("520x380")
    root.configure(bg="#0f172a")

    style = ttk.Style()
    style.theme_use("clam")

    style.configure("TLabel", background="#0f172a", foreground="white", font=("Helvetica", 11))

    # ---------------- TITLE ---------------- #
    title = tk.Label(
        root,
        text="Movie Recommendation System",
        font=("Helvetica", 18, "bold"),
        bg="#0f172a",
        fg="#38bdf8"
    )
    title.pack(pady=20)

    # ---------------- FORM ---------------- #
    frame = tk.Frame(root, bg="#1e293b", padx=25, pady=25)
    frame.pack(pady=10)

    # Genre
    ttk.Label(frame, text="Preferred Genre").grid(row=0, column=0, sticky="w", pady=10)
    genre_var = tk.StringVar()
    ttk.Entry(frame, textvariable=genre_var, width=30).grid(row=0, column=1)

    # Mood
    ttk.Label(frame, text="Current Mood (happy/sad/excited/mysterious)").grid(row=1, column=0, sticky="w", pady=10)
    mood_var = tk.StringVar()
    ttk.Entry(frame, textvariable=mood_var, width=30).grid(row=1, column=1)

    # ---------------- BUTTON ---------------- #
    btn = tk.Button(
        root,
        text="Get Recommendations 🎥",
        command=recommend,
        bg="#38bdf8",
        fg="black",
        font=("Helvetica", 12, "bold"),
        padx=12,
        pady=6
    )
    btn.pack(pady=20)

    # ---------------- FOOTER ---------------- #
    footer = tk.Label(
        root,
        text="AI-based Rule System ✨",
        bg="#0f172a",
        fg="#94a3b8",
        font=("Helvetica", 9)
    )
    footer.pack(side="bottom", pady=10)

    root.mainloop()


# ---------------- RUN ---------------- #
if __name__ == "__main__":
    run_app()


import json      # for reading the projects.json file
import random    # for picking a random project
import os        # for building the file path
import customtkinter as ctk  # the GUI library
from tkinter import messagebox

# Create the main window
root = ctk.CTk()
# Set the window size (slightly wider to fit the two side-by-side frames nicely)
root.geometry("750x450")
# Use dark mode for all widgets
ctk.set_appearance_mode("dark")

# File handling
scriptdir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(scriptdir, "projects.json"), "r", encoding="utf-8") as f:
    projects = json.load(f)

# Main script
def info():
    messagebox.showinfo("Guide", "Enter a difficulty (easy, medium, hard), a language (python, javascript, java, c++, c#, go, rust etc.) and a category (General, web, data or game) to generate a project.")

def spit_project():
    difficulty = difficulty_entry.get().strip().lower()
    language = language_entry.get().lower().strip()
    category = category_entry.get().lower().strip()

    matches = []
    for p in projects:
        if p["difficulty"] == difficulty:
            if language in p["languages"]:
                if category == p["category"]:
                    matches.append(p)

    if len(matches) == 0:
        project_show.configure(
            text="No projects found.\nCheck difficulty, language or category for spelling errors", 
            wraplength=320, 
            font=("Inter", 18), 
            text_color="red"
        )
        return

    chosen = random.choice(matches)
    languages = ", ".join(chosen["languages"])

    project_show.configure(
        text=f"{chosen['title']}\n({chosen['difficulty']})\n\nLanguages: {languages}\n\nCategory: {chosen['category']}", 
        wraplength=320, 
        font=("Inter", 18), 
        text_color="white"
    )

# --- GRID CONFIGURATION ---
# Column 0 is the left sidebar (fixed/smaller), Column 1 is the right display (expands)
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=2)

# Row 0 is the title bar, Row 1 is the main content area (expands to fill height)
root.rowconfigure(0, weight=0)
root.rowconfigure(1, weight=1)

# --- 1. TITLE STRETCHING ACROSS THE WHOLE WIDTH ---
title_frame = ctk.CTkFrame(root, fg_color="transparent")
title_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(15, 10))

title = ctk.CTkLabel(title_frame, text="NextBuild", font=("Inter", 50, "italic"))
title.pack()

# --- 2. LEFT FRAME (INPUTS & BUTTONS) ---
left_frame = ctk.CTkFrame(root)
left_frame.grid(row=1, column=0, sticky="nsew", padx=(20, 10), pady=(0, 20))

# Text box for the language
language_entry = ctk.CTkEntry(left_frame, placeholder_text="Language", width=200)
language_entry.pack(pady=(25, 8), padx=20)

# Text box for the difficulty
difficulty_entry = ctk.CTkEntry(left_frame, placeholder_text="Difficulty", width=200)
difficulty_entry.pack(pady=8, padx=20)

# Text box for the category
category_entry = ctk.CTkEntry(left_frame, placeholder_text="Category", width=200)
category_entry.pack(pady=8, padx=20)

# Help button
help_button = ctk.CTkButton(left_frame, text="Help", text_color="black", fg_color="white", hover_color="grey", width=200, command=info)
help_button.pack(pady=(20, 8), padx=20)

# Generate button
generate = ctk.CTkButton(left_frame, text="Generate.", text_color="black", fg_color="white", hover_color="grey", width=200, command=spit_project)
generate.pack(pady=8, padx=20)

# --- 3. RIGHT FRAME (SHOW PROJECT) ---
right_frame = ctk.CTkFrame(root)
right_frame.grid(row=1, column=1, sticky="nsew", padx=(10, 20), pady=(0, 20))

# Center the project output inside the right frame
project_show = ctk.CTkLabel(right_frame, text="Your generated project will appear here.", text_color="gray", font=("Inter", 16))
project_show.pack(expand=True, padx=20, pady=20)

# Pressing Enter also runs spit_project()
root.bind("<Return>", lambda event: spit_project())

# Text shown in the window's title bar
root.title("NextBuild - Project Generator")

# Start the app and keep the window open
root.mainloop()


import tkinter as tk
import time

def generator(root, next):
    root.title("Random Name Generator")
    root.geometry("300x400")

    names = [
        "Mochi", "Cookie", "Peaches", "Tom", "Sylvester",
        "Felix", "Garfield", "Pluto", "Clover", "Kat"
    ]

    categories = {
        "Mochi": "Food",
        "Cookie": "Food",
        "Peaches": "Food",
        "Tom": "Characters",
        "Sylvester": "Characters",
        "Felix": "Characters",
        "Garfield": "Characters",
        "Pluto": "Misc",
        "Clover": "Misc",
        "Kat": "Misc"
    }

    selected = [None]

    def make(category):
        possible = []

        for name in names:
            if categories[name] == category:
                possible.append(name)

        index = int(time.time()) % len(possible)

        selected[0] = possible[index]
        result.config(text=selected[0])

    def choose():
        if selected[0] is not None:
            misc.grid_remove()
            save.grid_remove()
            food.grid_remove()
            label.grid_remove()
            result.grid_remove()
            character.grid_remove()

            next(selected[0])

    label = tk.Label(root, text="Choose a Category")

    food = tk.Button(
        root, text="Food",
        command=lambda: make("Food")
    )

    character = tk.Button(
        root, text="Character",
        command=lambda: make("Characters")
    )

    misc = tk.Button(
        root, text="Misc",
        command=lambda: make("Misc")
    )

    save = tk.Button(
        root,
        text="I Like This One!",
        command=choose
    )

    result = tk.Label(
        root,
        text="",
        font=("Times New Roman", 18)
    )

    label.grid(row=0, column=0, columnspan=3, pady=20)
    food.grid(row=1, column=0)
    character.grid(row=1, column=1)
    misc.grid(row=1, column=2)
    result.grid(row=2, column=0, columnspan=3, pady=20)
    save.grid(row=3, column=0, columnspan=3, pady=20)

import os
import tkinter as tk


# Decisions are always in this order: 1 = brave, 2 = smart, 3 = peaceful.


CHECKPOINT_FILE = "checkpoint.txt"

# Information about the current game
game = {"name": "", "choices": ""}

# Parts of the window (they are created in setup_window)
window = None
text_label = None
button_frame = None


#WINDOW HELPERS

def setup_window():
    global window, text_label, button_frame
    window = tk.Tk()
    window.title("THE CAT CAFE")
    window.geometry("540x360")
    text_label = tk.Label(window, text="", wraplength=490, font=("Arial", 14), justify="left")
    text_label.pack(padx=20, pady=20)
    button_frame = tk.Frame(window)
    button_frame.pack(padx=20, fill="x")


def show_text(message):
    text_label.config(text=message)


def clear_buttons():
    for widget in button_frame.winfo_children():
        widget.destroy()


def add_button(label, command):
    tk.Button(button_frame, text=label, font=("Arial", 12), wraplength=470,
              command=command).pack(fill="x", pady=3)


def show_lines(lines, then):
    # Shows one line at a time. Each click on Continue calls this function again
    # with one line less (recursion). When no lines are left, it calls then().
    clear_buttons()
    if len(lines) == 0:
        then()
        return
    show_text(lines[0])
    add_button("Continue", lambda: show_lines(lines[1:], then))


def ask(first, second, third, then):
    # Three buttons in a fixed order. then() receives "1", "2" or "3".
    clear_buttons()
    add_button(f"Brave: {first}", lambda: then("1"))
    add_button(f"Smart: {second}", lambda: then("2"))
    add_button(f"Peaceful: {third}", lambda: then("3"))


#CHECKPOINT FILE

def save_checkpoint(next_part):
    with open(CHECKPOINT_FILE, "w") as f:
        f.write(f"{next_part}\n{game['choices']}\n")


def read_checkpoint():
    # Returns [next_part, choices], or an empty list if there is no usable save.
    if not os.path.exists(CHECKPOINT_FILE):
        return []
    with open(CHECKPOINT_FILE, "r") as f:
        lines = f.read().split("\n")
    if len(lines) < 2 or lines[0] not in ["2", "3", "4", "5"]:
        return []
    return lines


# THE BAKERY
def play_bakery():
    name = game["name"]
    show_lines([f"My name is {name} and it's my first day in the bakery!",
                "Ring ring... ring ring...",
                f"Princess: Hello, {name} I need a cake delivered to the castle immediately!"],
               bakery_choice)


def bakery_choice():
    ask("Say 'I'll make sure you get your cake on time!'",
        "Check the map to ensure the cake will be delivered safely.",
        "Ask the princess to wait as the cake is not yet ready.",
        bakery_result)


def bakery_result(choice):
    game["choices"] = game["choices"] + choice
    save_checkpoint(2)
    if choice == "1":
        reaction = "The princess says she can't wait to see you."
    elif choice == "2":
        reaction = "You study the map and make sure all your supplies are packed."
    else:
        reaction = "The princess says she will wait for the fresh cake as long as it doesn't take too long."
    show_lines([reaction,
                f"{game['name']} packs the cake and starts their adventure!",
                "Checkpoint 1 saved."],
               play_bubble_forest)

# LEVEL 1 

def play_bubble_forest():
    show_lines(["Level 1: The Bubble Forest",
                "In order to succeed in this quest and earn the maximum amount of coins you must avoid the bubbles at all costs."],
               bubble_forest_choice)


def bubble_forest_choice():
    ask("Run straight through the bubbles!",
        "Manouver around the bubbles to avoid them.",
        "Sit quietly and wait for the bubbles to float away.",
        bubble_forest_result)


def bubble_forest_result(choice):
    game["choices"] = game["choices"] + choice
    save_checkpoint(3)
    if choice == "1":
        reaction = "You wallk through the bubbles and lose some of your coins."
    elif choice == "2":
        reaction = "You manouver around the bubbles gaining the most coins."
    else:
        reaction = "You look for the safest path but lose some coins along the way."
    show_lines([reaction, "Checkpoint 2 saved."], play_underwater)


# LEVEL 2 

def play_underwater():
    # Level 2 is the scoring code. It has no story decision.
    show_lines(["Level 2: Underwater", "[the scoring level goes here]"], underwater_done)


def underwater_done():
    save_checkpoint(4)
    show_lines(["Checkpoint 3 saved."], play_final_boss)


# LEVEL 3 

def play_final_boss():
    show_lines(["Level 3: The final boss",
                "In order to succeed in this quest and earn the maximum amount of coins you must defeat the final boss and save the princess."],
               final_boss_choice)


def final_boss_choice():
    ask("Charge at the boss and fight!",
        "Trick the boss into walking into its own trap.",
        "Run away and hide from the boss.",
        final_boss_result)


def final_boss_result(choice):
    game["choices"] = game["choices"] + choice
    save_checkpoint(5)
    if choice == "1":
        reaction = "You leap at the boss with your claws out!"
    elif choice == "2":
        reaction = "You lay a trap with a trail of cake crumbs. The boss walks right into it!"
    else:
        reaction = "You hide behind a rock and wait for the boss to lose its guard."
    show_lines([reaction], show_ending)


# THE ENDING 

def show_ending():
    # Count how often each type of decision was chosen
    choices = game["choices"]
    brave = choices.count("1")
    smart = choices.count("2")
    peaceful = choices.count("3")

    if brave >= 2:
        ending = ("ENDING: The Fearless Hero\n"
                  "The whole kingdom cheers for the cat who never backed down. The princess makes you captain of the royal guard!")
    elif smart >= 2:
        ending = ("ENDING: The Clever Baker\n"
                  "The princess is amazed by your clever plans. She asks you to be the royal advisor, and to bake for the castle every day!")
    elif peaceful >= 2:
        ending = ("ENDING: The Kind Friend\n"
                  "You were kind and gentle, the princess gives you a medal for your kindness.")
    else:
        ending = ("ENDING: The Perfect Balance\n"
                  "You were brave, smart and kind. The princess opens the Whisker & Whisk Bakery's second shop, right inside the castle!")

    # The game is finished, so the saved checkpoint is not needed any more
    if os.path.exists(CHECKPOINT_FILE):
        os.remove(CHECKPOINT_FILE)

    clear_buttons()
    show_text(f"Your choices: Brave = {brave}, Smart = {smart}, Peaceful = {peaceful}\n\n{ending}\n\nTHE END")
    add_button("Quit", window.destroy)


# STARTING THE GAME 

def start_story(name):
    name = name.strip()
    if name == "":
        name = "Mochi"
    game["name"] = name
    game["choices"] = ""
    play_bakery()


def ask_name():
    clear_buttons()
    show_text("What is your cat's name?")
    name_box = tk.Entry(button_frame, font=("Arial", 14))
    name_box.pack(fill="x", pady=5)
    add_button("Start", lambda: start_story(name_box.get()))
    name_box.focus()


def new_game():
    # If the character code already gave us the name, do not ask again
    if game["name"] == "":
        ask_name()
    else:
        start_story(game["name"])


def continue_game():
    saved = read_checkpoint()
    game["choices"] = saved[1]
    part = int(saved[0])
    if part == 2:
        play_bubble_forest()
    elif part == 3:
        play_underwater()
    elif part == 4:
        play_final_boss()
    else:
        show_ending()


def begin():
    if len(read_checkpoint()) > 0:
        clear_buttons()
        show_text("Welcome back! Do you want to continue your saved game?")
        add_button("Continue saved game", continue_game)
        add_button("Start a new game", new_game)
    else:
        new_game()


def main(name=None):
    # name can be passed in if the character code already asked for it
    setup_window()
    if name is not None:
        game["name"] = name
    begin()
    window.mainloop()


if __name__ == "__main__":
    main()

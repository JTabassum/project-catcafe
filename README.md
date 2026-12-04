# Cat Cafe

## The application

This is a text-based adventure game where you play as a cat taking and
delivering strange orders in peculiar places.

The current program is an underwater adventure. The player chooses a cat and
an outfit, chooses a difficulty, collects bubbles and treasure, avoids enemies
and obstacles, and receives a final Tkinter results window. The story,
character, clothing, scoring, and name-generator modules are separate
prototype pieces for the game.

## The team

| Full name | GitHub username |
|-----------|-----------------|
| Juveria Tabassum | @JTabassum |
| Tania Bagchi | @taniabagchi-hue |
| Josephine | @mvrv-gi |
| Kithusha | @Kithusha |

## Running it

From the repository directory, run: play.py to play the final game

## Design

The project uses the Python standard library. `main.py` contains the main
character, movement, scoring, level, file-I/O, command-line, and Tkinter
classes and functions. `story.py` provides a Tkinter branching story with
checkpoint file I/O, while `chooseyourcharacter.py`, `generator.py`,
`clothes.py`, and `display.py` provide GUI screens for character setup and
outfit display. `server_juveria.py` is a socket prototype that accepts TCP
connections and handles each connection in a thread.

The level stores visited positions in a set and looks up bubbles, treasures,
enemies, and obstacles at each position. A position lookup is O(1) on average,
and checking one complete level is O(n), where n is the number of positions in
the selected difficulty. The lists and dictionaries used for level setup are
small, so this is fast enough for an interactive terminal game.

The Tkinter GUI and terminal entry point are not yet a completed unified
networked server/client application.

the final game with all merged code is called play.py and is available to play. 

## Required Files

| File | What it is |
|------|------------|
| [`MILESTONES.md`](MILESTONES.md) | Course requirements for all four milestones |
| [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md) | Team slices and milestone commit evidence |
| [`AI-USAGE.md`](AI-USAGE.md) | AI policy and team disclosure |
| [`main.py`](main.py) | Main terminal game entry point with character setup, movement, scoring, CSV storage, argparse, and Tkinter results |
| [`story.py`](story.py) | Tkinter branching story, recursive text display, checkpoint save/load, and ending calculation |
| [`chooseyourcharacter.py`](chooseyourcharacter.py) | Tkinter character-selection screen |
| [`generator.py`](generator.py) | Tkinter random cat-name generator |
| [`clothes.py`](clothes.py) | Tkinter outfit-selection screen and outfit image switching |
| [`display.py`](display.py) | Tkinter final character/outfit display and vertical movement buttons |
| [`server_juveria.py`](server_juveria.py) | TCP socket server prototype that handles requests in threads |
| [`score_collection2.py`](score_collection2.py) | Scoring prototype with a class, difficulty arguments, CSV output, and Tkinter window |
| [`InputLoops.py`](InputLoops.py) | Prototype terminal input loop for choosing and confirming a cat |
| [`MILESTONE 1.py`](MILESTONE%201.py) | Experimental Milestone 1 prototype; currently has a syntax error and is not the supported entry point |
| [`Bubble collector (Kithusha)`](Bubble%20collector%20(Kithusha)) | Text prototype for bubbles, special items, and underwater score flow |
| [`SIMPLECOMPUTERPLAYER`](SIMPLECOMPUTERPLAYER) | Prototype enemy/computer-player behavior using a dictionary and random speed choices |
| [`tania main`](tania%20main) | Prototype underwater level using a class, difficulty settings, score, enemies, and obstacles |
| [`Juveria's Main`](Juveria's%20Main) | Tkinter GUI launcher that wires character creation, name generation, clothing, and display |
| [`cal.png`](cal.png), [`sia.png`](sia.png), [`ginger.png`](ginger.png) | Base character images |
| [`cal_in_apron.png`](cal_in_apron.png), [`cal_in_hoodie.png`](cal_in_hoodie.png), [`cal_in_t.png`](cal_in_t.png) | Calico outfit images |
| [`sia_in_apron.png`](sia_in_apron.png), [`sia_in_hoodie.png`](sia_in_hoodie.png), [`sia_in_t.png`](sia_in_t.png) | Siamese outfit images |
| [`ginger_in_apron.png`](ginger_in_apron.png), [`ginger_in_hoodie.png`](ginger_in_hoodie.png), [`ginger_in_t.png`](ginger_in_t.png) | Ginger outfit images |
| [`.gitignore`](.gitignore) | Git ignore rules |

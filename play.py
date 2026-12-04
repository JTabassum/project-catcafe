import argparse
import asyncio
import csv
import os
import socket
import threading
import time
import tkinter as tk
from tkinter import ttk


# =====================================================================
# 1. NAME GENERATOR SERVER (server_juveria.py)
# =====================================================================

names: dict[str, list[str]] = {
    "Food": ["Mochi", "Cookie", "Peaches"],
    "Characters": ["Tom", "Felix", "Garfield"],
    "Misc": ["Pluto", "Clover", "Kat"]
}

class Handler:
    def __init__(self, conn):
        self.conn = conn

    def handle(self):
        try:
            print("Request Started")
            data = self.conn.recv(1024).decode('utf-8')
            if data:
                category = data.strip()
                if category in names:
                    response = ', '.join(names[category])
                else:
                    response = "Invalid category"
                self.conn.sendall(response.encode('utf-8'))
        except Exception as e:
            print(f"Error handling request: {e}")
        finally:
            print("Request Completed")
            self.conn.close()
            
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind(("127.0.0.1", 5000))
    server.listen()

    print("Server is running!")

    while True:
        conn, address = server.accept()
        print(f"Connection from {address}")

        handler = Handler(conn)
        thread = threading.Thread(target=handler.handle)
        thread.start()


# =====================================================================
# 2. CHARACTER CREATION (chooseyourcharacter, generator, clothes, display)
# =====================================================================

def create(root, next, open_generator):
    root.title("Choose Your Character!")
    root.geometry("300x400")

    label = tk.Label(
        root,
        text="Choose your character:",
        font=("Times New Roman", 15),
    )

    def choose_animal(animal):
        label.config(text="Are you sure?")

        cal_button.grid_remove()
        sia_button.grid_remove()
        gin_button.grid_remove()

        def char_name():
            y.grid_remove()
            n.grid_remove()

            label.config(text=f"Name your {animal}!")

            name = ttk.Entry(root, width=25)
            name.grid(row=2, column=0, columnspan=3, pady=10)

            def use_generator():
                label.grid_remove()
                name.grid_remove()
                enter.grid_remove()
                random.grid_remove()

                open_generator(animal)

            random = tk.Button(
                root,
                text="Generator",
                command=use_generator
            )
            random.grid(row=4, column=1, pady=20)

            def submit_name():
                character_name = name.get().strip()

                if character_name:
                    label.grid_remove()
                    name.grid_remove()
                    enter.grid_remove()
                    random.grid_remove()

                    next(animal, character_name)

            enter.configure(command=submit_name)
            enter.grid(row=3, column=2)

        def go_back():
            y.grid_remove()
            n.grid_remove()

            label.config(text="Choose your character:")

            cal_button.grid()
            sia_button.grid()
            gin_button.grid()

        y = tk.Button(root, text="Yes", command=char_name)
        n = tk.Button(root, text="No", command=go_back)

        y.grid(row=3, column=0)
        n.grid(row=3, column=1)

    cal_button = tk.Button(
        root, text="Calico",
        command=lambda: choose_animal("Calico")
    )

    sia_button = tk.Button(
        root, text="Siamese",
        command=lambda: choose_animal("Siamese")
    )

    gin_button = tk.Button(
        root, text="Ginger",
        command=lambda: choose_animal("Ginger")
    )

    enter = tk.Button(root, text="Enter")

    label.grid(row=0, column=0, columnspan=3, padx=10, pady=10)
    cal_button.grid(row=2, column=0, pady=20)
    sia_button.grid(row=2, column=1, pady=20)
    gin_button.grid(row=2, column=2, pady=20)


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


def clothes(root, show_outfit, animal, top="Hoodie"):
    root.title("Choose Your Clothes!")
    root.geometry("300x400")

    tops = ["Hoodie", "Apron", "T-Shirt"]
    top = top.split(" and ", 1)[0]

    selected = {"top": top}
    history = []
    
    top_index = [tops.index(top)]

    clothes_files = {
        ("Calico", "Hoodie"): "cal_in_hoodie.png",
        ("Calico", "Apron"): "cal_in_apron.png",
        ("Calico", "T-Shirt"): "cal_in_t.png",
        ("Siamese", "Hoodie"): "sia_in_hoodie.png",
        ("Siamese", "Apron"): "sia_in_apron.png",
        ("Siamese", "T-Shirt"): "sia_in_t.png",
        ("Ginger", "Hoodie"): "ginger_in_hoodie.png",
        ("Ginger", "Apron"): "ginger_in_apron.png",
        ("Ginger", "T-Shirt"): "ginger_in_t.png",
    }
    cats = {
            ("Calico"): "cal.png",
            ("Siamese"): "sia.png",
            ("Ginger"): "ginger.png",
        }
    
    photo = tk.PhotoImage(file=cats[(animal)])
    
    label = tk.Label(root, text="Choose Your Outfit!", font=("Times New Roman", 15))
    label.grid(row=0, column=0, columnspan=3, pady=10)
    
    clothes_label = tk.Label(root, text=top, font=("Times New Roman", 15))
    clothes_label.grid(row=1, column=0, columnspan=3)
    
    character = tk.Label(root, image=photo)
    setattr(character, "image", photo)
    character.grid(row=2, column=1)
    
    def update():
        current_top = tops[top_index[0]]
        new_photo = tk.PhotoImage(file=clothes_files[(animal, current_top)])
        character.configure(image=new_photo)
        setattr(character, "image", new_photo)
        clothes_label.config(text=current_top)

    def previous():
        history.append(tops[top_index[0]])
        top_index[0] = (top_index[0] - 1) % len(tops)
        update()

    def next():
        history.append(tops[top_index[0]])
        top_index[0] = (top_index[0] + 1) % len(tops)
        update()

    def finish_outfit():
        left_button.grid_remove()
        right_button.grid_remove()
        done_button.grid_remove()
        character.grid_remove()  
        clothes_label.grid_remove()  
        label.grid_remove() 
        selected["top"] = tops[top_index[0]]
        show_outfit(selected["top"])

    left_button = tk.Button(root, text="←", command=previous)
    right_button = tk.Button(root, text="→", command=next)
    done_button = tk.Button(root, text="Done", command=finish_outfit)

    left_button.grid(row=2, column=0)
    right_button.grid(row=2, column=2)

    done_button.grid(row=3, column=2, pady=10) 


def display(root, animal, character_name, outfit):
    root.title("Say Hi!")
    root.geometry("300x400")
    
    top = outfit.split(" and ", 1)[0]
    image_files = {
        ("Calico", "Hoodie"): "cal_in_hoodie.png",
        ("Calico", "Apron"): "cal_in_apron.png",
        ("Calico", "T-Shirt"): "cal_in_t.png",
        ("Siamese", "Hoodie"): "sia_in_hoodie.png",
        ("Siamese", "Apron"): "sia_in_apron.png",
        ("Siamese", "T-Shirt"): "sia_in_t.png",
        ("Ginger", "Hoodie"): "ginger_in_hoodie.png",
        ("Ginger", "Apron"): "ginger_in_apron.png",
        ("Ginger", "T-Shirt"): "ginger_in_t.png",
    }

    photo = tk.PhotoImage(file=image_files[(animal, top)])
    label = tk.Label(
        root,
        text=f"This is {character_name}!",
        font=("Times New Roman", 15),
    )
    label.place(x=0, y=10, width=280)

    character = tk.Label(root, image=photo)
    setattr(character, "image", photo)
    character.place(x=(280 - photo.width()) // 2, y=50)
    
    y = [50]
    def up():
        if y[0] < 10:
            y[0] = 10
        y[0] = y[0] - 5
        character.place(y=y[0])

    def down():
        if y[0] > 200:
            y[0] = 200
        y[0] = y[0] + 5
        character.place(y=y[0])

    u = tk.Button(root, text="↑", command=up)
    d = tk.Button(root, text="↓", command=down)
    
    u.place(x=115, y=250, width=50, height=30)
    d.place(x=115, y=285, width=50, height=30)

    def start_story_window():
        root.destroy()
        main(character_name)

    cont = tk.Button(root, text="Start Game", command=start_story_window)
    cont.place(x=95, y=330, width=90, height=30)


# =====================================================================
# 3. SCORING, LEADERBOARD, PLAYER, SCORE & SOCKET CLIENT/SERVER
# =====================================================================

HOST, PORT = '127.0.0.1', 50007
DATA_SIZE = 1024

# send the message to server and receiving message from server
def event(player_num, event):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT)) # blocking
        print(f'PLayer {player_num} connected')
        time.sleep(5)
        message=str(player_num)+','+event
        client.sendall(message.encode())
        reply = client.recv(DATA_SIZE) # blocking
        print(f'Server response: {reply.decode()}')


# A player's informations including how many scores, special items, reset, and result functions.
class Player():
    def __init__(self, points:int, score: int, level:int, total_special:int, enemy:int, player:int)->None:
        self.points=points#bubbles in underwater
        self.score=score
        self.level=level
        self.total_special=total_special
        self.enemy=enemy
        self.player=player
        #to store the collected shields
        self.shield:list[str]=[]#stack

    #points increase by 1 and score increases by 10, when bubbles is collected. 
    def bubble(self)->str:
        self.points+=1
        self.score+=10
        return(f'\n\nBubble:{self.points}')

    #score increases by 20 and special item increases by 1, when the player collect special item.
    def special_item_collection(self)->str:
        self.score+=20
        self.total_special+=1
        return(f'\n\nSpecial item:{self.total_special}')

    #for easy difficulty level score is reduced by 5 and enemy is increased by 1
    def easyEnemies_hit(self)->str:
        if len(self.shield)<=0:
            #no negative in scores
            if(self.score>=5):
                self.score-=5
            self.enemy+=1
            return(f'\n\nNumber of enimies:{self.enemy}')
        self.shield.pop()
        return f'Shield procted the player'

    #for medium difficulty level score is reduced by 10 and enemy is increased by 1
    def mediumEnemies_hit(self)->str:
        if len(self.shield)<=0:
            if(self.score>=10):
                self.score-=10
            self.enemy+=1
            return(f'\n\nNumber of enimies:{self.enemy}')
        self.shield.pop()
        return f'Shield procted the player'

    #for hard difficulty level score is reduced by 15 and enemy is increased by 1
    def hardEnemies_hit(self)->str:
        if len(self.shield)<=0:
            if(self.score>=15):
                self.score-=15
            self.enemy+=1
            return(f'\n\nNumber of enimies:{self.enemy}')
        self.shield.pop()
        return f'Shield procted the player'
        
    #Display the current score of the player
    def current_score(self)->None:
        print(f'Current Score:{self.score}')

    #When moving to the next level reset the points, score, level, special score and enemy.
    def reset(self)->None:
        self.points=0
        self.score=0
        self.level=self.level+1
        self.total_special=0
        self.special_score=0
        self.enemy=0

    #Display a player's results.(score, points, enemy...)
    def result(self)->None:
        scores=[
            {'Player':self.player, 
             'Score':self.score, 
             'Points':self.points, 
             'Special_items':self.total_special, 
             'Number of enemy':self.enemy,
             'Level':self.level}
            ]
        with open('data.csv', 'a') as output_file:
            writer = csv.DictWriter(output_file, fieldnames=['Player', 'Score', 'Points', 'Special_items', 'Number of enemy', 'Level' ])
            writer.writeheader()
            writer.writerows(scores)

    #Milestone 3
    #append the collected shield to the shield.
    def shield_collection(self)->str:
        self.shield.append("T")
        return f'Shield Collected'


# Earlier Score class preserved intact
class Score():
    def __init__(self, points:int, score: int, level:int, total_special:int, enemy:int, player:int)->None:
        self.points=points
        self.score=score
        self.level=level
        self.total_special=total_special
        self.enemy=enemy
        self.player=player

    def bubble(self)->str:
        self.points+=1
        self.score+=10
        return(f'\n\nBubble:{self.points}')

    def special_item_collection(self)->str:
        self.score+=20
        self.total_special+=1
        return(f'\n\nSpecial item:{self.total_special}')

    def easyEnemies_hit(self)->str:
        self.score-=5
        self.enemy+=1
        return(f'\n\nNumber of enimies:{self.enemy}')

    def mediumEnemies_hit(self)->str:
        self.score-=10
        self.enemy+=1
        return(f'\n\nNumber of enimies:{self.enemy}')

    def hardEnemies_hit(self)->str:
        self.score-=15
        self.enemy+=1
        return(f'\n\nNumber of enimies:{self.enemy}')

    def current_score(self)->None:
        print(f'Current Score:{self.score}')

    def reset(self)->None:
        self.points=0
        self.score=0
        self.level=self.level+1
        self.total_special=0
        self.special_score=0
        self.enemy=0

    def result(self)->None:
        scores=[
            {'Player':self.player, 
             'Score':self.score, 
             'Points':self.points, 
             'Special_items':self.total_special, 
             'Number of enemy':self.enemy,
             'Level':self.level}
            ]
        with open('data.csv', 'a') as output_file:
            writer = csv.DictWriter(output_file, fieldnames=['Player', 'Score', 'Points', 'Special_items', 'Number of enemy', 'Level' ])
            writer.writeheader()
            writer.writerows(scores)


# Checking the positions of the player and coins, if it overlaps, increase score by 1           
def position()->int:
    score:int=0
    positions={
        "player":[{"x":10,"y":20}],
        "coins":[{"x":20,"y":45},{"x":35,"y":30}]
        }

    if positions["player"][0]["x"] == positions["coins"][0]["x"] and positions["player"][0]["y"] == positions["coins"][0]["y"] : 
        score+=1
    if positions["player"][0]["x"] == positions["coins"][1]["x"] and positions["player"][0]["y"] == positions["coins"][1]["y"] :
        score+=1

    return score


def next_level(level:int=0):
    if level==3:
        return 
    return next_level(level+1)


# Let the user choose the difficulty level of the game
def difficulty():
    parser=argparse.ArgumentParser(description='Difficulty level of the game (easy, medium, hard)')
    parser.add_argument('-d','--difficulty', choices=['easy','medium','hard'], help='Enter the level of difficulty you want.' )
    return parser.parse_args()   


# In a GUI show who is the winner of the finished level by looping through player dict
def winner(players:dict)->None:
    player_num:int=0
    high_score:int=0
    root=tk.Tk()
    root.title('Winner')
    for num,values in players.items():
        if values.score>high_score:
            high_score=values.score
            player_num=num
    main_title:str=f'PLAYER {player_num} IS THE WINNER'
    score_text:str=f'High Score: {high_score}'
    label_2=tk.Label(root, text=main_title, font=('Arial', 18))
    label_2.pack(padx=4, pady=3)
    label_1 = tk.Label(root, text=score_text, font=('Arial', 18))
    label_1.pack(padx=10, pady=5)
    
    root.mainloop()


# creating players
def create_players()->dict:
    players:dict={
        1:Player(3, 10, 1, 0, 7, 2), 2:Player(1, 30, 1, 6, 4, 2)
    }
    return players


# A function that returns the player number and scores in a list to use that in sorting
def scores(players:dict)->list[tuple[int, int]]:
    added_scores: list[tuple[int, int]] = []
    for num,values in players.items():
        added_scores.append((num,values.score))
    return added_scores


# compare the scores of players and put the highest score in the front
def merge(left: list[tuple[int, int]], right: list[tuple[int, int]]) -> list[tuple[int, int]]:
    result: list[tuple[int, int]] = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index][1] >= right[right_index][1]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1
    result += left[left_index:] + right[right_index:]
    return result


# divide the list until it has one element and call merge function to arrange them from highest to lowest and return the list. 
def merge_sort(scores: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if len(scores)<=1:
        return scores

    middle=len(scores)//2

    left=merge_sort(scores[:middle])
    right=merge_sort(scores[middle:])

    return merge(left,right)


# Create a leader board using the merge_sort and gui
def leader_board(players:dict)->None:
    player_scores:list=scores(players)
    sorted_scores=merge_sort(player_scores)
    root=tk.Tk()
    root.title('Leader Board')
    title=tk.Label(root, text="CAT CAFE LEADER BOARD",font=('Arial',20))
    title.pack(padx=20, pady=10)
    label_1=tk.Label(root, text="",font=('Arial',15))
    label_1.pack(padx=23,pady=13)
    text:str=""
    rank:int=1
    for player_num, score in sorted_scores:
        text+=f'{rank}.Player {player_num}: {score}\n'
        rank+=1
    label_1.config(text=text)
    root.mainloop()


players=create_players()

async def handle(reader, writer):
    addr = writer.get_extra_info('peername')
    print(f'{addr} connected')
    while True:
        data = await reader.read(DATA_SIZE)
        if not data:
            break 

        message=data.decode()
        parts=message.split(',')
        player_num:int=int(parts[0])
        event:str=parts[1]
    
        if(event=="Bubble"):
            result=players[player_num].bubble()
        elif(event=="Special"):
            result=players[player_num].special_item_collection()
        elif(event=="Shield"):
            result=players[player_num].shield_collection()
        elif(event=="Easy_Enemy_Hit"):
            result=players[player_num]. easyEnemies_hit()
        elif(event=="Hard_Enemy_Hit"):
            result=players[player_num]. hardEnemies_hit()
        elif(event=="Medium_Enemy_Hit"):
            result=players[player_num].mediumEnemies_hit()
        else:
            result='INVALID EVENT'

        print(result)
        print(f'Player {player_num} score: {players[player_num].score}')
                
        writer.write('Event received'.encode())
        await writer.drain()

    writer.close()
    print(f'{addr} disconnected')
    
async def score_server_main():
    server = await asyncio.start_server(handle, HOST, PORT)
    print(f'Listening on port {PORT}')
    async with server:
        await server.serve_forever()


# =====================================================================
# 4. UNDERWATER ADVENTURE CLASS (Level 2 Logic + Tkinter Integration)
# =====================================================================

class UnderwaterAdventure:

    def __init__(self, difficulty):
        self.difficulty = difficulty

        self.position = 0
        self.score = 0
        self.health = 3
        self.max_health = 3

        self.bubbles_collected = 0
        self.treasures_collected = 0
        self.pearls = 0
        self.enemy_hits = 0

        self.visited = set()
        self.game_over = False

        # EASY DIFFICULTY
        if difficulty == "easy":
            self.length = 14

            self.bubbles = [1, 3, 5, 9, 11, 13]
            self.treasures = [4, 8]

            self.enemies = {
                6: "crouch"
            }

            self.obstacles = {
                2: "jump",
                10: "jump",
                12: "crouch"
            }

            self.required_bubbles = 5
            self.required_treasures = 1

        # MEDIUM DIFFICULTY
        elif difficulty == "medium":
            self.length = 20

            self.bubbles = [1, 3, 5, 7, 9, 11, 13, 15, 17]
            self.treasures = [4, 8, 12]

            self.enemies = {
                6: "crouch",
                14: "jump"
            }

            self.obstacles = {
                2: "jump",
                10: "crouch",
                16: "jump",
                18: "crouch"
            }

            self.required_bubbles = 6
            self.required_treasures = 2

        # HARD DIFFICULTY
        else:
            self.length = 26

            self.bubbles = [
                1, 3, 5, 7, 9, 11,
                13, 15, 17, 19, 21, 23
            ]

            self.treasures = [4, 8, 12, 16]

            self.enemies = {
                6: "crouch",
                14: "jump",
                20: "crouch"
            }

            self.obstacles = {
                2: "jump",
                10: "crouch",
                18: "jump",
                22: "crouch",
                24: "jump"
            }

            self.required_bubbles = 8
            self.required_treasures = 3

    # COLLECTING BUBBLES
    def collect_bubble(self):
        self.bubbles_collected += 1
        self.score += 10

        if self.difficulty == "easy":
            if self.health < self.max_health:
                self.health += 1

        elif self.difficulty == "medium":
            if self.bubbles_collected % 3 == 0:
                if self.health < self.max_health:
                    self.health += 1

        print("Collected a bubble! +10 points.")
        print("Health:", self.health)
        return f"Collected a bubble! +10 points. Health: {self.health}"

    # COLLECTING TREASURE
    def collect_treasure(self):
        self.treasures_collected += 1
        self.score += 20
        self.pearls += 20

        print("Collected treasure! +20 points.")
        print("Earned 20 pearls!")
        return "Collected treasure! +20 points. Earned 20 pearls!"

    # ENEMY DAMAGE
    def enemy_hit(self):
        self.enemy_hits += 1
        self.health -= 1

        if self.difficulty == "easy":
            self.score -= 5

        elif self.difficulty == "medium":
            self.score -= 10

        elif self.difficulty == "hard":
            self.score -= 15

        print("An enemy hit you!")
        print("Lost 1 health.")
        print("Health:", self.health)

        if self.health <= 0:
            self.game_over = True

        return f"An enemy hit you! Lost 1 health. Health: {self.health}"

    # OBSTACLE DAMAGE
    def obstacle_hit(self):
        self.score -= 5
        msg = "You hit an obstacle! Lost 5 points."

        if self.difficulty == "easy":
            print("You hit an obstacle!")
            print("Lost 5 points.")
            msg = "You hit an obstacle! Lost 5 points."

        elif self.difficulty == "medium":
            print("You hit an obstacle!")
            print("Lost 5 points.")
            msg = "You hit an obstacle! Lost 5 points."

        elif self.difficulty == "hard":
            self.health -= 1
            print("You hit an obstacle!")
            print("Lost 5 points and 1 health.")
            msg = "You hit an obstacle! Lost 5 points and 1 health."

        print("Health:", self.health)

        if self.health <= 0:
            self.game_over = True

        return f"{msg} Health: {self.health}"

    # WARNINGS
    def show_warning(self):
        next_position = self.position + 1

        if next_position in self.enemies:
            print("WARNING! An enemy is approaching!")
            print("Avoid it by:", self.enemies[next_position].upper())
            return f"WARNING! An enemy is approaching!\nAvoid it by: {self.enemies[next_position].upper()}"

        elif next_position in self.obstacles:
            print("WARNING! An obstacle is approaching!")
            print("Avoid it by:", self.obstacles[next_position].upper())
            return f"WARNING! An obstacle is approaching!\nAvoid it by: {self.obstacles[next_position].upper()}"

        return "Path ahead is clear!"

    # CHECK CURRENT LOCATION
    def check_location(self, action):
        position = self.position

        if position in self.visited:
            return ""

        self.visited.add(position)

        if position in self.bubbles:
            return self.collect_bubble()

        elif position in self.treasures:
            return self.collect_treasure()

        elif position in self.enemies:
            if action == self.enemies[position]:
                print("You avoided the enemy!")
                return "You avoided the enemy!"
            else:
                return self.enemy_hit()

        elif position in self.obstacles:
            if action == self.obstacles[position]:
                print("You avoided the obstacle!")
                return "You avoided the obstacle!"
            else:
                return self.obstacle_hit()

        return "You swam forward safely."

    # DISPLAY PLAYER STATUS
    def show_status(self):
        print("\n----------------------")
        print("UNDERWATER ADVENTURE")
        print("----------------------")
        print("Position:", self.position, "/", self.length)
        print("Health:", self.health, "/", self.max_health)
        print("Score:", self.score)
        print("Bubbles:", self.bubbles_collected)
        print("Treasures:", self.treasures_collected)
        print("Pearls:", self.pearls)
        print("----------------------")
        return (
            f"UNDERWATER ADVENTURE ({self.difficulty.upper()})\n"
            f"Position: {self.position} / {self.length}   |   "
            f"Health: {self.health} / {self.max_health}\n"
            f"Score: {self.score}   |   "
            f"Bubbles: {self.bubbles_collected}/{self.required_bubbles}   |   "
            f"Treasures: {self.treasures_collected}/{self.required_treasures}   |   "
            f"Pearls: {self.pearls}"
        )

    # ORIGINAL CONSOLE PLAY METHOD PRESERVED
    def play(self):
        print("\nWelcome to the Underwater Adventure!")

        while self.position < self.length and not self.game_over:
            self.show_status()
            self.show_warning()

            action = input(
                "\nWhat would you like to do?\n"
                "R = Right\n"
                "J = Jump\n"
                "C = Crouch\n"
                "Enter your choice: "
            ).strip().lower()

            if action in ["r", "right"]:
                action = "right"
            elif action in ["j", "jump"]:
                action = "jump"
            elif action in ["c", "crouch"]:
                action = "crouch"
            else:
                print("Invalid choice. Try again.")
                continue

            self.position += 1
            self.check_location(action)

        if self.game_over:
            print("\nGAME OVER!")
            return False

        if (self.bubbles_collected >= self.required_bubbles
                and self.treasures_collected >= self.required_treasures):
            print("\nLEVEL COMPLETE!")
            return True
        else:
            print("\nLEVEL INCOMPLETE!")
            return False


# =====================================================================
# 5. STORY & LEVELS IN TKINTER (Bakery -> Level 1 -> Level 2 -> Level 3 -> Ending)
# =====================================================================

# Decisions are always in this order: 1 = brave, 2 = smart, 3 = peaceful.
CHECKPOINT_FILE = "checkpoint.txt"

# Information about the current game
game = {"name": "", "choices": ""}

# Parts of the window (they are created in setup_window)
window: tk.Tk | None = None
text_label: tk.Label | None = None
button_frame: tk.Frame | None = None


# WINDOW HELPERS
def setup_window():
    global window, text_label, button_frame
    window = tk.Tk()
    window.title("THE CAT CAFE")
    window.geometry("540x400")
    text_label = tk.Label(window, text="", wraplength=490, font=("Arial", 13), justify="left")
    text_label.pack(padx=20, pady=15)
    button_frame = tk.Frame(window)
    button_frame.pack(padx=20, fill="x")


def show_text(message):
    assert text_label is not None
    text_label.config(text=message)


def clear_buttons():
    assert button_frame is not None
    for widget in button_frame.winfo_children():
        widget.destroy()


def add_button(label, command):
    assert button_frame is not None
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


# CHECKPOINT FILE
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


# LEVEL 1: THE BUBBLE FOREST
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


# LEVEL 2: UNDERWATER ADVENTURE (TKINTER GUI)
def play_underwater():
    clear_buttons()
    show_text("Level 2: Underwater Adventure\n\nChoose your difficulty level:")
    add_button("Easy", lambda: start_underwater_gui("easy"))
    add_button("Medium", lambda: start_underwater_gui("medium"))
    add_button("Hard", lambda: start_underwater_gui("hard"))


def start_underwater_gui(difficulty_choice):
    level = UnderwaterAdventure(difficulty_choice)

    def update_underwater_screen(event_message="Welcome to the Underwater Adventure!"):
        clear_buttons()

        if level.game_over:
            finish_underwater_gui(level, "GAME OVER!")
            return

        if level.position >= level.length:
            if (level.bubbles_collected >= level.required_bubbles
                    and level.treasures_collected >= level.required_treasures):
                finish_underwater_gui(level, "LEVEL COMPLETE!")
            else:
                finish_underwater_gui(level, "LEVEL INCOMPLETE!")
            return

        status_block = (
            f"{level.show_status()}\n\n"
            f"{event_message}\n\n"
            f"{level.show_warning()}\n\n"
            "What would you like to do?"
        )
        show_text(status_block)

        add_button("Right (R)", lambda: take_turn("right"))
        add_button("Jump (J)", lambda: take_turn("jump"))
        add_button("Crouch (C)", lambda: take_turn("crouch"))

    def take_turn(action):
        level.position += 1
        msg = level.check_location(action)
        update_underwater_screen(msg)

    update_underwater_screen()


def finish_underwater_gui(level, outcome_title):
    clear_buttons()
    players[1] = Player(
        level.bubbles_collected,
        level.score,
        2,
        level.treasures_collected,
        level.enemy_hits,
        1
    )
    players[1].result()

    results_text = (
        f"{outcome_title}\n\n"
        f"FINAL RESULTS\n"
        f"Score: {level.score}\n"
        f"Health: {level.health}\n"
        f"Bubbles: {level.bubbles_collected}\n"
        f"Treasures: {level.treasures_collected}\n"
        f"Pearls: {level.pearls}\n"
        f"Enemy hits: {level.enemy_hits}"
    )
    show_text(results_text)
    add_button("Continue", underwater_done)


def underwater_done():
    save_checkpoint(4)
    show_lines(["Checkpoint 3 saved."], play_final_boss)


# LEVEL 3: THE FINAL BOSS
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

    if os.path.exists(CHECKPOINT_FILE):
        os.remove(CHECKPOINT_FILE)

    clear_buttons()
    show_text(f"Your choices: Brave = {brave}, Smart = {smart}, Peaceful = {peaceful}\n\n{ending}\n\nTHE END")
    add_button("View Leaderboard & Quit", quit_to_leaderboard)


def quit_to_leaderboard():
    assert window is not None
    window.destroy()
    winner(players)
    leader_board(players)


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
    assert button_frame is not None
    name_box = tk.Entry(button_frame, font=("Arial", 14))
    name_box.pack(fill="x", pady=5)
    add_button("Start", lambda: start_story(name_box.get()))
    name_box.focus()


def new_game():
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
    setup_window()
    if name is not None:
        game["name"] = name
    begin()
    assert window is not None
    window.mainloop()


# =====================================================================
# 6. MAIN ENTRY POINT
# =====================================================================

if __name__ == "__main__":
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    score_thread = threading.Thread(target=lambda: asyncio.run(score_server_main()), daemon=True)
    score_thread.start()

    root = tk.Tk()
    root.title("Main")
    root.geometry("300x400")

    def show(animal, character_name):
        def show_outfit(outfit):
            display(root, animal, character_name, outfit)

        clothes(root, show_outfit, animal, "Hoodie")

    def open_generator(animal):
        def show_generated_name(character_name):
            show(animal, character_name)

        generator(root, show_generated_name)

    create(root, show, open_generator)

    root.mainloop()
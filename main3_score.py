import argparse
import json
import tkinter as tk
import csv
from client_score3 import event


#A player's informations including how many scores, special items, reset, and result funtcions. Also the level of difficulty the player chose. 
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
        #self.hit_fish=True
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
    

    
#Checking the positinos of the player and coins, if it overlabs, increase score by 1           
def position()->None:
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


#moving to the next level
'''
def next_level(level:int=0):
    if level==3:
        return 
    return next_level(level+1)
    '''

#Let the user to choose the difficulty level of the game
def difficulty():
        #want to find a way for case sensitive
        parser=argparse.ArgumentParser(description='Difficulty level of the game (easy, medium, hard)')
        parser.add_argument('-d','--difficulty', choices=['easy','medium','hard'], help='Enter the level of difficulty you want.' )
        return parser.parse_args()   


#In a GUI show who is the winner of the finished level by looping through player dict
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


###Milestone 3

 

#creating players
def create_players()->dict:
    players:dict={
        1:Player(3, 10, 1, 0, 7, 2), 2:Player(1, 30, 1, 6, 4, 2)
    }
    return players


#A function that returns the player number and scores in a list to use that in sorting
def scores(players:dict)->list:
    added_scores:int[list]=[]
    for num,values in players.items():
        added_scores.append((num,values.score))
    return added_scores


#compare the scores of players and put the highest score in the front
def merge(left,right):
    result:int[list]=[]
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

#divide the list until it has one element and call merge function to arrange them from highes to lowest and return the list. 
def merge_sort(scores:list)->list:
    if len(scores)<=1:
        return scores

    middle=len(scores)//2

    left=merge_sort(scores[:middle])
    right=merge_sort(scores[middle:])

    return merge(left,right)

#Create a leader board using the merge_sort and gui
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




###TESTING
if __name__=="__main__":
    players=create_players()
    winner(players)
    leader_board(players)
    
    
   





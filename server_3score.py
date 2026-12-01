import asyncio 
#importing the create_player function from group file to create players
from main3_score import create_players

HOST, PORT = '127.0.0.1', 50007
DATA_SIZE = 1024
players=create_players()

async def handle(reader, writer):
    # get the client's address and port
    addr = writer.get_extra_info('peername')
    print(f'{addr} connected')
    while True:
        # wait for client's data
        data = await reader.read(DATA_SIZE)

        # if no data client disconnected
        if not data:
            break 

        #decode the message because we want to print based on the event that happend.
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
                
               

        
        #encode(changing the str to bytes) after we print everthing based on event
        writer.write('Event received'.encode())
        await writer.drain()

    writer.close()
    print(f'{addr} disconnected')
    
async def main():
    # create a socket and tell it what function will handle incoming connections
    server = await asyncio.start_server(handle, HOST, PORT)
    print(f'Listening on port {PORT}')
    async with server:
        # continuously wait for connections and handle them
        await server.serve_forever()

asyncio.run(main())
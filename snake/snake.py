import random
import time
import keyboard

keys_down = []

def add_tuple(a,b):
    return (a[0]+b[0],a[1]+b[1])
def tuple_in_list(tup:tuple,lis:list):
    #print(tup)
    #print(type(tup))
    #print(lis)
    #if len(tup) == 1:
        #print(tup)
    for i in lis:
        x = i[0] == tup[0]

        y = i[1] == tup[1]
        if x and y:
            return True

    return False


            


def pos_in_bounds(pos):
    x = pos[0]
    y = pos[1]

    bound_x = x < 8 and x > -1
    bound_y = y < 8 and y > -1
    if bound_x and bound_y:
        return True
    else:
        return False
class game():
    def __init__(self):
        self.snake_pos = [(4,4),(3,4),(2,4),(1,4)]
        self.apple_pos = []
        self.apple_amount = 5
        self.running = True
        self.board = [['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '], ['  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  ']]
        self.spawn_apple()
        self.update_board()
        self.print_board()
    def check_dir(self,vect):
        pot_pos = add_tuple(self.snake_pos[0],vect)
        if pot_pos == self.snake_pos[1]:
            return False
        else:
            return True
    def spawn_apple(self):
        #print("apple spawned")
        for i in range(self.apple_amount - len(self.apple_pos)):
            while True:
                
                pot_coord = (random.randint(0,7),random.randint(0,7))
                if not (pot_coord in self.snake_pos or pot_coord in self.apple_pos):
                    
                    break
                elif len(self.snake_pos) >= 60:
                    pot_coord = None
                    break
            
            if pot_coord != None:
                print(pot_coord)
                self.apple_pos.append(pot_coord)
            


    def check_win(self):
        if len(self.snake_pos) >= 64:
            return True
        return False


    def move_snake(self,dir):
        
        
        
        
        temp_snake_pos = [add_tuple(self.snake_pos[0],dir)]
        if not pos_in_bounds(temp_snake_pos[0]):
            self.end("Hit Edge")
            return
        if tuple_in_list(temp_snake_pos[0],self.snake_pos):
            self.end("Hit itself")
            return
        #print(temp_snake_pos)
        #print(apple_pos)
        #print(tuple_in_list(temp_snake_pos,apple_pos))
        #print(type(temp_snake_pos))
        if tuple_in_list(temp_snake_pos[0],self.apple_pos):
            
            self.apple_pos.remove(temp_snake_pos[0])
            
            for i in range(len(self.snake_pos)):
                temp_snake_pos.append(self.snake_pos[i])
            self.snake_pos = temp_snake_pos
            self.spawn_apple()
            
            self.update_board()
            self.print_board()  
        else:
            for i in range(len(self.snake_pos)-1):
                temp_snake_pos.append(self.snake_pos[i])
            self.snake_pos = temp_snake_pos
            self.update_board()
            self.print_board() 
        
        


    def update_board(self):
        
        for x in range(len(self.board)):
            for y in range(len(self.board[x])):
                self.board[x][y] = "  "
        for x,y in self.snake_pos:
            if self.snake_pos[0] == (x,y):
                self.board[x][y] = "X"
            else:
                self.board[x][y] = "N"
        for x,y in self.apple_pos:
            self.board[x][y] = "Ò"
        #
        for x in range(len(self.board)):
            for y in range(len(self.board[x])):
                if self.board[x][y] == "  ":
                    self.board[x][y] = " "
            
    

    def print_board(self):
        #for x in reversed(range(8)):
         #   for y in range(8):
          #      print("|" + str(self.board[y][x]),end="")
           # print("|")
        

        print(f"|{self.board[0][7]}|{self.board[1][7]}|{self.board[2][7]}|{self.board[3][7]}|{self.board[4][7]}|{self.board[5][7]}|{self.board[6][7]}|{self.board[7][7]}|\n|{self.board[0][6]}|{self.board[1][6]}|{self.board[2][6]}|{self.board[3][6]}|{self.board[4][6]}|{self.board[5][6]}|{self.board[6][6]}|{self.board[7][6]}|\n|{self.board[0][5]}|{self.board[1][5]}|{self.board[2][5]}|{self.board[3][5]}|{self.board[4][5]}|{self.board[5][5]}|{self.board[6][5]}|{self.board[7][5]}|\n|{self.board[0][4]}|{self.board[1][4]}|{self.board[2][4]}|{self.board[3][4]}|{self.board[4][4]}|{self.board[5][4]}|{self.board[6][4]}|{self.board[7][4]}|\n|{self.board[0][3]}|{self.board[1][3]}|{self.board[2][3]}|{self.board[3][3]}|{self.board[4][3]}|{self.board[5][3]}|{self.board[6][3]}|{self.board[7][3]}|\n|{self.board[0][2]}|{self.board[1][2]}|{self.board[2][2]}|{self.board[3][2]}|{self.board[4][2]}|{self.board[5][2]}|{self.board[6][2]}|{self.board[7][2]}|\n|{self.board[0][1]}|{self.board[1][1]}|{self.board[2][1]}|{self.board[3][1]}|{self.board[4][1]}|{self.board[5][1]}|{self.board[6][1]}|{self.board[7][1]}|\n|{self.board[0][0]}|{self.board[1][0]}|{self.board[2][0]}|{self.board[3][0]}|{self.board[4][0]}|{self.board[5][0]}|{self.board[6][0]}|{self.board[7][0]}|\n\n\n\n\n\n")

    def end(self, mes):
        self.running = False
        print(mes)
        


new_game = game()

init_time = time.time()
past_time = None
direction = (1,0)
sum_time = 0
#while new_game.running:
time.sleep(5)
while True:
    dt = 0.0

    if past_time == None:
        dt = time.time() - init_time
    else:
        dt = time.time() - past_time
    
    past_time = time.time()
    
    
    
    
    if keyboard.is_pressed("W"):
        if new_game.check_dir((0,1)):
            direction = (0,1)
    if keyboard.is_pressed("S"):
        if new_game.check_dir((0,-1)):
            direction = (0,-1)
    if keyboard.is_pressed("A"):
        if new_game.check_dir((-1,0)):
            direction = (-1,0)
    if keyboard.is_pressed("D"):
        if new_game.check_dir((1,0)):
            direction = (1,0)

    sum_time += dt
    
    if sum_time > 0.5:
        #print("reset")
        new_game.move_snake(direction)
        sum_time = 0
        if new_game.check_win():
            
            break
    if not new_game.running:
        print("closed")
        break
    
    
    #print(1/dt)
    
    
    
    

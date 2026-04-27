# Advanced Programming 2025-2026
# Assignment 2 - Tic Tac Toe
# Mohammed Anan
# 202410005

class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    # this returns the player name
    def get_name(self):
        return self.name

    def get_symbol(self):
        return self.symbol


class Game:

    def __init__(self, p1, p2):
        # board as list of 9 empty spaces
        self.board = [' ' for _ in range(9)]
        self.p1 = p1
        self.p2 = p2
        self.current_player = p1  # p1 always starts

    def display_board(self):
        b = self.board
        print(b[0] + " | " + b[1] + " | " + b[2])
        print("----------")
        print(b[3] + " | " + b[4] + " | " + b[5])
        print("----------")
        print(b[6] + " | " + b[7] + " | " + b[8])
        print("")

    def make_move(self, pos, player):
        i = pos - 1
        if self.board[i] != ' ':
            print("sorry this place is taken")
            return False
        self.board[i] = player.get_symbol()
        return True

    def check_winner(self):
        b = self.board
        # rows
        if b[0]==b[1]==b[2] and b[0]!=' ': return True
        if b[3]==b[4]==b[5] and b[3]!=' ': return True
        if b[6]==b[7]==b[8] and b[6]!=' ': return True
        # columns
        if b[0]==b[3]==b[6] and b[0]!=' ': return True
        if b[1]==b[4]==b[7] and b[1]!=' ': return True
        if b[2]==b[5]==b[8] and b[2]!=' ': return True
        # diagonal
        if b[0]==b[4]==b[8] and b[0]!=' ': return True
        if b[2]==b[4]==b[6] and b[2]!=' ': return True
        return False

    def is_draw(self):
        for cell in self.board:
            if cell == ' ':
                return False
        return True

    def switch_player(self):
        if self.current_player == self.p1:
            self.current_player = self.p2
        else:
            self.current_player = self.p1


# start the game

n1 = input("Player 1 enter your name: ")
n2 = input("Player 2 enter your name: ")

p1 = Player(n1, 'X')
p2 = Player(n2, 'O')

again = 'y'

while again == 'y':

    game = Game(p1, p2)
    print("\n new game start \n")

    while True:
        game.display_board()

        pos = int(input(game.current_player.get_name() + " (" + game.current_player.get_symbol() + ") choose 1-9: "))

        if pos < 1 or pos > 9:
            print("wrong number try again")
            continue

        ok = game.make_move(pos, game.current_player)
        if not ok:
            continue

        if game.check_winner():
            game.display_board()
            print(game.current_player.get_name() + " wins !!")
            break

        if game.is_draw():
            game.display_board()
            print("draw !!")
            break

        game.switch_player()

    again = input("play again? y/n: ")

print("bye!")

# challenges:
# i had trouble with the check_winner function at first
# i wrote it wrong and it wasnt detecting the diagonal
# i fixed it by going through each case one by one
# no external help was used

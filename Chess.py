class Piece:
    def __init__(self, color):
        self.color = color

    def is_valid_move(self, start, end):
        raise NotImplementedError("This method should be overridden by subclasses")

    def __str__(self):
        return f"{self.__class__.__name__}({self.color})"
    

class Pawn(Piece):
    is_first_move = True
    def __init__(self, color):
        super().__init__(color)
        self.is_first_move = True
    
    def is_valid_move(self, start, end):
        if (is_first_move):
            # Pawn can move two squares forward on its first move
            if self.color == 'white':
                if (end[0] == start[0]) and (end[1] == start[1] + 1 or end[1] == start[1] + 2):
                    self.is_first_move = False
                    return True
                else: 
                    return False
            else:
                if (end[0] == start[0]) and (end[1] == start[1] - 1 or end[1] == start[1] - 2):
                    self.is_first_move = False
                    return True
                else: 
                    return False
        else:
            # Pawn can move one square forward after its first move
            if self.color == 'white':
                return end[0] == start[0] and end[1] == start[1] + 1
            else:
                return end[0] == start[0] and end[1] == start[1] - 1
    def __str__(self):
        return f"Pawn({self.color})"
    
class Knight(Piece):
    def __init__(self, color):
        super().__init__(color)
    def is_valid_move(self, start, end):
        return (abs(start[0] - end[0]) * abs(start[1] - end[1]) == 2)
    def __str__(self):
        return f"Knight({self.color})"
    
class Bishop(Piece):
    def __init__(self, color):
        super().__init__(color)
    def is_valid_move(self, start, end):
        return abs(start[0] - end[0]) == abs(start[1] - end[1])
    def __str__(self):
        return f"Bishop({self.color})"

class Rook(Piece):
    def __init__(self, color):
        super().__init__(color)
    def is_valid_move(self, start, end):
        return (start[0] == end[0] or start[1] == end[1])
    def __str__(self):
        return f"Rook({self.color})"

class Queen(Piece):
    def __init__(self, color):
        super().__init__(color)
    def is_valid_move(self, start, end):
        return (start[0] == end[0] or start[1] == end[1] or 
                abs(start[0] - end[0]) == abs(start[1] - end[1]))
    def __str__(self):
        return f"Queen({self.color})"
    
class King(Piece):
    def __init__(self, color):
        super().__init__(color)
    def is_valid_move(self, start, end):
        return (abs(start[0] - end[0]) <= 1 and abs(start[1] - end[1]) <= 1)
    def __str__(self):
        return f"King({self.color})"
    
chess_board = [[None for _ in range(8)] for _ in range(8)];

def initialize_board():
    global chess_board
    chess_board = [
        [Rook('black'), Knight('black'), Bishop('black'), Queen('black'), King('black'), Bishop('black'), Knight('black'), Rook('black')],
        [Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black')],
        [None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None],
        [Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white')],
        [Rook('white'), Knight('white'), Bishop('white'), Queen('white'), King('white'), Bishop('white'), Knight('white'), Rook('white')]
    ]
    
def print_board():
    for row in chess_board:
        print(" | ".join(str(piece) if piece else "None" for piece in row))
        print("-" * 50)
    
initialize_board()
print_board()
# encapsulation code 

class Players:
    def __init__(self, state, jr_no, name, matches):
        self.__state = state
        self.__jr_no = jr_no
        self.__name = name
        self.__matches = matches

    def setState(self, state):
        self.__state = state

    def getState(self):
        return self.__state

    def setJrNo(self, jr_no):
        self.__jr_no = jr_no

    def getJrNo(self):
        return self.__jr_no

    def setName(self, name):
        self.__name = name

    def getName(self):
        return self.__name

    def setMatches(self, matches):
        self.matches = matches

    def getMatches(self):
        return self.__matches

    def display(self):
        print("State:", self.__state)
        print("Jersey No:", self.__jr_no)
        print("Name:", self.__name)
        print("Matches:", self.__matches)

player1 = Players("India", 7, "Virat Kohli", 254)
player1.display()   

player2 = Players("Australia", 9, "Steve Smith", 128)
player2.display()
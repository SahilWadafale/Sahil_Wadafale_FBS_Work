class storeBookDetails:
    def __init__(self,bid,name,price,author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author
    
    def setBid(self,bid):
        self.bid = bid
    def getBid(self):
        return self.bid
    def setName(self,name):
        self.name = name
    def getName(self):
        return self.name
    def setPrice(self,price):
        self.price = price
    def getPrice(self):
        return self.price
    def setAuthor(self,author):
        self.author = author
    def getAuthor(self):
        return self.author
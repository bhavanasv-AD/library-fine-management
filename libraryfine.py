class libraryfine:
    def __init__(self):
        self.name=input("book name:")
        self.id=int(input("book id:"))
        self.d=int(input("return day:"))
        self.fine=""
    def cal(self):
        if self.d>=5 and self.d<10:
            self.fine=300
            print("pay fine:",self.fine)
        elif self.d<5:
            print("thank you and you have time to return book")
        else:
            print("you are not allowed to buy books hereafter")
l=libraryfine()
l.cal()


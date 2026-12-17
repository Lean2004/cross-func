class bankAccount:
    __balance: float 
    __owner: str


    def __init__(self, owner, balance):
        self.__owner = owner
        self.__balance = balance


    def deposit(self, amount):
        if (amount<=0):
            raise ValueError("Invalid amount!")
        self.__balance += amount


    def getBalance(self):
        return self.__balance


    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount!")
        if amount > self.__balance:
            raise ValueError("Insufficient funds!")
        self.__balance -= amount
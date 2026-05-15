class Account:
    def __init__(self):
        self.balance = 0

class Bank:
    def __init__(self):
        self.data = {}
        self.list_transfers = []

    def create_account(self, name: str):
        if self.data.get(name):
            print("the account already exists")
            return
        self.data[name] = Account()

    @staticmethod
    def deco(funk):
        def wrapper(*args, **kwargs):
            if args[0].data.get(args[1]):
                return funk(*args, **kwargs)
            print("account not found")
        return wrapper

    @deco
    def delete_account(self, name: str):
        self.data.pop(name)
    
    @deco
    def deposit(self, name: str, amount: int):
        self.data[name].balance += amount
        return 1
    
    @deco
    def subtract_balance(self, name: str, amount: int):
        if amount > self.data[name].balance:
            print("operation is not possible")
            return 0
        self.data[name].balance -= amount
        return 1
    
    @deco
    def check_balance(self, name: str):
        print(f"Name: {name} || Balance: {self.data[name].balance}")

    def transfer(self, sender, recipient, amount):
        ret = self.subtract_balance(sender, amount)
        if ret != 0:    
            ret = self.deposit(recipient, amount)
            if ret != 1:
                self.deposit(sender, amount)
                return
            self.list_transfers.append(f"{sender} to {recipient}, amount: {amount}")

    def check_list_transfer(self):
        print("Transfers:")
        if len(self.list_transfers) == 0:
            print("There have been no operations yet")
        for i in self.list_transfers:
            print(i)


def main():
    bank = Bank()
    print("==============================================================")
    bank.create_account("kolkol")
    bank.deposit("kolkol", 100)

    bank.create_account("david")

    bank.transfer("kolkol", "dav1id", 10)

    bank.check_balance("kolkol")
    bank.check_balance("david")

    bank.check_list_transfer()
    print("==============================================================")

if __name__ == "__main__":
    main()
# Question 1

class SavingsAccount:

    # Constructor
    def __init__(self, account_id, balance, previous_balance, annual_interest_rate):
        self.account_id = account_id
        self.balance = balance
        self.previous_balance = previous_balance
        self.annual_interest_rate = annual_interest_rate

    # Change interest rate
    def set_interest_rate(self, rate):
        self.annual_interest_rate = rate

    # Calculate monthly interest rate
    def get_monthly_interest_rate(self):
        return self.annual_interest_rate / 12 / 100

    # Calculate monthly interest
    def get_monthly_interest(self):
        return self.balance * self.get_monthly_interest_rate()

    # Calculate percentage change in balance
    def get_balance_change_percent(self):
        change = self.balance - self.previous_balance
        return (change / self.previous_balance) * 100

    # Withdraw money
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance = self.balance - amount

    # Deposit money
    def deposit(self, amount):
        self.balance = self.balance + amount


# Main function
def main():

    account = SavingsAccount(1122, 20000, 18500, 4.5)

    account.withdraw(2500)

    account.deposit(3000)

    print("Account ID:", account.account_id)
    print("Current Balance: $", round(account.balance, 2))
    print("Monthly Interest Rate:", account.get_monthly_interest_rate())
    print("Monthly Interest: $", round(account.get_monthly_interest(), 2))
    print("Balance Change Percent:", round(account.get_balance_change_percent(), 2), "%")


main()

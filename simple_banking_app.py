# defining global variables
balance = 0.0
kyc_documents ={}

def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)

def check_kyc(**docs):
   if len(kyc_documents) == 0:
        print("KYC NOT DONE!!!")
        print("=================")
   else:
        for doc in kyc_documents:
            print(f"{doc}: {kyc_documents[doc]}")

# defining the functions for banking operations
def check_balance():
    print("Checking balance...")
    print(f"Your current balance is {balance} INR")
    print("========================================")

def deposit(amount):
    global balance
    if amount > 0:
        balance += amount
    else:
        print("ENTER SOME POSITIVE AMOUNT VALUE FOR DEPOSIT !!!")
        print("==================================================")
    print(f"Your current balance is {balance} INR")
    print("========================================")

def withdraw(amount):
    global balance
    if amount < 0:
        print("CAN NOT WITHDRAW NEGATIVE AMOUNT !!!")
        print("=======================================")
    elif amount > balance:
        print("INSUFFICIENT BALANCE")
        print("========================")
    else:
        balance -= amount
        print(f"Your current balance is {balance} INR")
        print("=========================================")

if __name__ == "__main__":
    print("===========================")
    print("Welcome to ABC Banking App")
    print("===========================")

    # Infinite loop for user to choose option
    while True:
        print("1. Check balance")
        print("2. Deposit amount")
        print("3. Withdraw amount")
        print("4. Check KYC")
        print("5. Update KYC")
        print("6. Quit")
        choice = input("Enter your choice (1-6) : ")
        print("==================================")

        if choice == '1':
            check_balance()
        elif choice == '2':
            amt = float(input("Enter amount to deposit: "))
            deposit(amt)
            print(f"Amount deposited is {amt} INR")
        elif choice == '3':
            amt = float(input("Enter amount to withdraw: "))
            withdraw(amt)
            print(f"Amount withdrawn is {amt} INR")
        elif choice == '4':
            check_kyc()
        elif choice == '5':
            kyc_docs ={}
            n_documents = int(input("Enter the number of documents you want to check: "))
            for i in range(n_documents):
                key = input("Enter the document type: ")
                value = input("Enter the document value: ")
                kyc_docs[key] = value
            update_kyc(kyc_docs)
            print("KYC Updated !")
            print("==================")
        elif choice == '6':
            break
        else:
            print("Invalid choice! Re-try")

    print("Thank you for banking with us")

import json
def add():
    credentials={"username":input("Enter username: "),"password":input("Enter password: "),"ccnum":input("Enter credit card number: "),"cclimit":int(input("Enter credit card limit: ")),"outstanding":0}
    with open("cc.json","w")as f:
        json.dump(credentials,f,indent=4)
def show():
    with open("cc.json","r")as f:
        res=json.load(f)
        print(res)
        if res:
            print("Username:",res["username"])
            print("Password:",res["password"])
            print("Credit Card Number:",res["ccnum"])
            print("Credit Card Limit:",res["cclimit"])
            print("Outstanding Amount:",res["outstanding"])
        else:
            print("No credit cards found on this credentials.")
def spend():
    ccnum = int(input("Enter credit card number: "))
    with open("cc.json","r") as f:
        result = json.load(f)
    if ccnum == int(result["ccnum"]):
        amount = int(input("Enter amount to spend: "))
        if amount + result["outstanding"] <= result["cclimit"]:
            result["outstanding"] += amount
            print("Transaction successful. New outstanding amount:", result["outstanding"])
            with open("cc.json","w") as f:
                json.dump(result, f, indent=4)
        else:
            print("Transaction declined. Exceeds credit limit.")
    else:
        print("Card not found.")
def pay():
    ccnum = int(input("Enter credit card number: "))
    with open("cc.json","r") as f:
        result = json.load(f)
    if ccnum == int(result["ccnum"]):
        amount = int(input("Enter amount to pay: "))
        if amount <= result["outstanding"]:
            result["outstanding"] -= amount
            print("Payment successful. New outstanding amount:", result["outstanding"])
            with open("cc.json","w") as f:
                json.dump(result, f, indent=4)
        else:
            print("Payment exceeds outstanding amount.")
    else:
        print("Card not found.")
def main():
    print("enter 1 to add,enter 2 to show,enter 3 to show spent,enter 4 to pay")
    user=int(input("enter a number: "))
    if user==1:
        add()
    elif user==2:
        show()
    elif user==3:
        spend()
    elif user==4:
        pay()
    else:
        print("please enter correct number")
main()
    
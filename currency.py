import sys

def currency(inr):
    usd = inr / 98
    return usd

def usd_to_inr(usd):
    inr = usd * 98
    return inr

if __name__ == "__main__":
    choice = int(sys.argv[1])
    amount = float(sys.argv[2])

    if choice == 1:
        usd = currency(amount)
        print("INR to USD is:", usd)

    elif choice == 2:
        inr = usd_to_inr(amount)
        print("USD to INR is:", inr)

    else:
        print("Invalid choice")

import sys

def currency(inr):
    usd = inr / 98
    return usd

def usd_to_inr(usd):
    inr = usd * 98
    return inr

if __name__ == "__main__":
    choice = int(sys.argv[1])

    if choice == 1:
        inr = float(sys.argv[2])
        usd = currency(inr)
        print("inr to usd is:", usd)

    else:
        usd = float(sys.argv[2])
        inr = usd_to_inr(usd)
        print("usd to inr is:", inr)
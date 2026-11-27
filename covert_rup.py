import sys

def currency(inr):
    usd = inr / 98
    return usd

if __name__ == "__main__":
    inr = int(sys.argv[1])
    usd = currency(inr)
    print("inr to usd is : ", usd)
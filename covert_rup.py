import sys

def currency(inr):
    usd = inr / 98
    return usd
def usd_to_inr(usd):
    inr = usd * 98


if __name__ == "__main__":
    inr = int(sys.argv[1])
    usd = currency(inr)
    inr = currency(usd)
    if choice == 1:
        print("inr to usd is : ", usd)
    else:
        print("usd to inr is : ", inr)
   
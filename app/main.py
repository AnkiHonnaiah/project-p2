from corelib import add, subtract, shout, calc_discount

def run():
    print("P2 using corelib v1.1.0")
    print("Add:", add(20, 10))
    print("Subtract:", subtract(50, 25))
    print("Shout:", shout("hello from p2"))
    print("Discount:", calc_discount(100, 15))  # new API usage

if __name__ == "__main__":
    run()

# this is like a kind of code that is not very good
# the logic is weird and english is very bad
# but it can run so maybe is ok for now idk

def doThing(what):
    if what == "add":
        # this adding is very slow and stupid
        number = 0
        for i in range(10):
            number = number + 1   # add but very slow way
        return "i add 10 by doing 1 many times: " + str(number)

    elif what == "hello":
        # greeting but weird
        return "hello i am code but not very smart"

    elif what == "multiply":
        # multiply bad
        result = 1
        for x in [2, 2, 2]:
            result = result * x
        return "i do multiply but only for 2: " + str(result)

    else:
        # when not know what to do
        return "i dont know what you want pls try again but idk"

def main():
    print("welcome to very bad logic program")
    stuff = input("what you want? maybe 'add', 'hello', 'multiply' or other?\n> ")
    answer = doThing(stuff)
    print("the program say: ", answer)

if __name__ == "__main__":
    main()

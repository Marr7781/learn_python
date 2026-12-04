# exception = an event that interrupts the flow of a program
# (ZeroDivisionError, TypeError, ValueError)
# 1. try, 2.except, 3.finally\

try:
    num = int(input("enter some num"))
    print(1/num)
except ZeroDivisionError:
    print("you cant divide by zero")
except TypeError:
    print("wrong type bud")
except ValueError as x:
    print(f"bruh, {x}") # x = err messages
except Exception:
    print("smtg wrong")

finally:
    print("all clear bud")

#finally itu utk cleanup, always run





# measure.py
'''from time import sleep, time

def measure(func):  # a decorator
    def wrapper(*args, **kwargs):
        t = time()  # gets current time
        result = func(*args, **kwargs)  # call the received function
        print(func.__name__, "took:", time() - t)
        return result  # return the function's output if any
    return wrapper   # <--- missing in your code

@measure
def f2(sleep_time=0.1):
    sleep(sleep_time)

if __name__ == "__main__":
    print("Running directly")'''


from time import sleep, time
def measure(func): # decorator
    def wrapper(*args, **kwargs):
        t = time() #get current time
        func(*args, **kwargs) #call the recieved function
        print(func.__name__, "took:", time() - t)
    return wrapper

@measure
def f2(sleep_time = 0.1):
    sleep(sleep_time)

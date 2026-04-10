def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def max_of_two(a,b):
    if a > b:
        return a
    else:
        return b

if __name__ == "__main__":
    print("Addition:", add(2,3))
    print("Subtraction:", subtract(10,1))
    print("Maximum:", max_of_two(5,3))
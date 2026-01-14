def create_message(prefix, *args):
    s = prefix + ": "
    for arg in args:
        s = s + str(arg) + " "
    print(s)

def create_mes (*args, **kwargs):
    #find the key in kwargs
    separator = kwargs.get("separator", " ")
    s = ""
    for arg in args:
        s += str(arg) + separator
    return s[:-1]

create_message("Status", "Temp", 25, "Degree")
create_message("Altert", "System", "is", "online")
create_mes("a", "b", separator = "=")


'''def mes(*args, **args):
    seperator = kwargs.get("seperator", " ")'''
    

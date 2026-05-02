#alphabet checker
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 
            'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
alph = str(input("Enter an alphabet: \n"))
if alph in alphabet:
    print("It is an alphabet")
else:
    print("It is not an alphabet")
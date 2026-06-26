import random
import string

def generate_password(length=12):
    #define character to use in the password
    char=string.ascii_letters+string.digits+string.punctuation
    #genearates password by randomly selecting charcters
    password=''.join(random.choice(char) for _ in range(length))
    return password
if __name__=="__main__"
    pass_length=int(input("enter desired password length: "))
    if(pass_length<1):
        print("password length must be atlest 1 character.")
    else:
        generate_password=generate_password(pass_length)
        print("Generated Password:",generate_password)
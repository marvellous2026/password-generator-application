import random 

LETTERS = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z",
           "A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

NUMBERS = ["0","1","2","3","4","5","6","7","8","9"]
SYMBOLS = ["!","#","$","%","&","(",")","*","+","?"]

def generate_password(num_letters, num_symbols, num_numbers):
    password_list = []
    for _ in range(num_letters):
        password_list.append(random.choice(LETTERS))
    for _ in range(num_symbols):
        password_list.append(random.choice(SYMBOLS))
    for _ in range(num_numbers):
        password_list.append(random.choice(NUMBERS))
    
    random.shuffle(password_list)
    
    password = "".join(password_list)
    return password

# if __name__ == "__main__":
#     print("Welcome to the Password Generator Application!")
#     num_letters = int(input("How many letters would you like in your password?\n"))
#     num_symbols = int(input("How many symbols would you like?\n"))
#     num_numbers = int(input("How many numbers would you like?\n"))
    
#     password = generate_password(num_letters, num_symbols, num_numbers)
#     print(f"Your generated password is: {password}")

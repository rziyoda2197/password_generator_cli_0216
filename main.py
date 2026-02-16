import random
import string

def generate():
    length = int(input("Uzunlik: "))
    chars = string.ascii_letters + string.digits
    password = "".join(random.choice(chars) for _ in range(length))
    print("Parol:", password)

generate()

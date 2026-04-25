import random
import string

print("=== Ritu's Password Generator ===")
length = int(input("Password কত অক্ষরের বানাবা? "))

chars = string.ascii_letters + string.digits + "!@#$%"
password = ''.join(random.choice(chars) for i in range(length))

print(f"\nতোমার Strong Password: {password}")
print("এইটা কপি করে রাখো। Hacker ও ভাঙতে পারবে না 😎")

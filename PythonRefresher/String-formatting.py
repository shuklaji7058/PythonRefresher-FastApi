"""
String Formatting
"""

first_name = "Anish"
print(f"Hie {first_name}")
# OR
print("Hie " + first_name)
# OR

sentence = "Hi {} {}"
last_name = "Shukla"
print(sentence.format(first_name, last_name))

print(f"Hi {first_name} {last_name} i hope your doing good!!")
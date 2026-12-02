##
# Chapter 11.8 - 11.11
# Strings, Character Values, Excape Sequences, and Unicode
##

# ===============================================
# PART 1 - String literals and length (11.8)
# ===============================================

print("----- Part 1: String literals and length -----")

greeting = "Hell0"                      # double quotes
reply = 'Hi there'                      # single quotes
message = 'He said "Hello"'             # single quotes let us use "" inside
contraction = "It's Friday"             # double quotes let us use ' inside

print(greeting)
print(reply)
print(message)
print(contraction)

print(len("World!"))                       # 6
print(len("Harry"))                        # 5
empty = ""
print(len(empty))                           # 0 - The empty string
print(len(" "))                             # 1 - a space is NOT empty

# ====================================================
# PART 2 - Concatenation (+) and repetition (*) (11.8)
# ====================================================
print("\n----- Part 2 - Concatenation (+) and repetition (*) -----")

firstName = "Paul"
lastName = "Vile"
print(firstName + lastName)
print(firstName + " " + lastName)

equals = "=" * 30
print(equals)

print("Echo..." * 5)
print("ab" + "cd")
print("cat" + " " + "dog")


# ====================================================
# PART 3 - Converting between numbers and strings (11.8)
# ====================================================

print("\n-----  Part 3: Converting between numbers and strings -----")

agentId = 1729
name = "Agent " + str(agentId)
print(name)

team = str(49) + "ers"
print(team)

price = float("17.29")          # text --> float
count = int("42")               # text --> int
print(price + 1)                # 18.29
print(count +135)             # 177
print(int(" 1729 "))            # spaces ignored
print(int("45") * float("1.5")) # 67.5

print("Hwy" + " " + str(72))          # Hwy 72

print("\nWhat if data was stored wrong?")
# print(int("x42"))
# print(float("17x29"))


# ====================================================
# PART 4 - Strings anc characters: indexing (11.8)
# ====================================================

print("\n----- Part 4: Indexing ----")
# S h a y d e n
# 0 1 2 3 4 5 6
# name = "Shayden"
# name = input("What is your first name?")
# first = name[0]
# second = name[1]
# last = name[len(name) - 1]
# print("First letter: " + first + " Second letter: " + second + " Last letter: " + last)

#word = "Python"
# word = input("First name? ")
# middle = word[len(word) // 2]
# print(middle)

# destination = "Eiffel Tower"
# print(destination[0] + " " + destination[7])

# name = "Ryan"
# print(name[len(name) - 1])          # IndexError


# UNICODE examples - Ctrl + Command + Space Bar
print(chr(127930))
print(ord("⛄"))      # ☃️
print(chr(9733))      # ★
print(ord("★"))
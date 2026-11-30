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

##
# Section 11.14 - Worked Example: Computing the Cost of Stamps
# A stamp machine takes dollar bills, gives first-class stamps,
# and returns the change as penny stamps.
# 
# The 7-step process
#   1. Understand the problem: inputs = , outputs =  
#   2. Work an example by hand: 
#       $1.00 with 49-cent stamps
#       100 // 49 = 2 first-class stamps
#       100 - 2 * 49 = 2 penny stamps
#   3. Pseudocode:
#       Read the number of dollars from the user
#       Convert dollars to pennies (dollars * 100)
#       First-class stamps = pennies // stamp price
#       Change = pennies - first-class stamps * stamp price
#       Print the number of first-class stamps
#       Print the number of penny stamps (the change)
#
#   First test case: 1
#   Second test case: 5
#   Third test case: 10
##

# The book uses 40 cent stamps. Create a constants for the things we do know
FIRST_CLASS_STAMP_PRICE = 49     # CENTS
PENNIES_PER_DOLLAR = 100

dollars = int(input("Enter number of dollars: "))

firstClassStamps = PENNIES_PER_DOLLAR * dollars // FIRST_CLASS_STAMP_PRICE
change = PENNIES_PER_DOLLAR * dollars - firstClassStamps * FIRST_CLASS_STAMP_PRICE

print("First class stamps: %7d" % firstClassStamps)
print("Penny stamps: %13d" % change)

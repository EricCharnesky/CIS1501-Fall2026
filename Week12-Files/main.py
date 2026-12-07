# relative path to file to open
import random
import os

# automatically close when the block is done
with open('data/data.txt') as data_file:
    data_contents = data_file.readlines()

print(data_contents)

if os.path.exists('data/data2.txt'):

    data_file = open('data/data2.txt')
    data_contents = data_file.readlines()
    data_file.close()

    print(data_contents)




my_file = open("example.txt")

# read file
contents = my_file.readlines()

# close file once we're done with it
my_file.close()

for line in contents:
    print(line, end="")

# open the file for writing - will create a file if it doesn't exist
# or if it does exist, it will erase the contents
file_to_write = open("testfile.txt", 'w')

# write to the file
file_to_write.write("line one\n")
file_to_write.write("line two\n")
file_to_write.write("line three\n")

# close the file
file_to_write.close()

# open file for appending
file_to_append_to = open('example.txt', 'a')

# write to the file
file_to_append_to.write("yay append mode!\n")

# close the file
file_to_append_to.close()

winning_white_numbers = []
lotto_winning_numbers_file = open('lotto.txt')
lotto_contents = lotto_winning_numbers_file.readlines()
lotto_winning_numbers_file.close()
for number in lotto_contents:
    winning_white_numbers.append(int(number))
winning_red_number = winning_white_numbers.pop()
#
# users_ticket_numbers = []
# while len(users_ticket_numbers) < 5:
#     try:
#         number = int(input("Enter a lotto number 1-69"))
#         if number < 1 or number > 69:
#             print("Invalid try again")
#         else:
#             if number in users_ticket_numbers:
#                 print("No repeats")
#             else:
#                 users_ticket_numbers.append(number)
#     except:
#         print("invalid entry, try again")
#
# while len(users_ticket_numbers) < 6:
#     try:
#         number = int(input("Enter a lotto number 1-26"))
#         if number < 1 or number > 26:
#             print("Invalid try again")
#         else:
#             users_ticket_numbers.append(number)
#     except:
#         print("invalid entry, try again")


def is_jackpot(winning_white_numbers, winning_red_number, white_numbers, red_number):
    red_matches = winning_red_number == red_number
    if red_matches:
        for user_number in white_numbers:
            if user_number not in winning_white_numbers:
                return False
        return True

    return False

for ticket in range(292_201_388):
    if ticket % 100_000 == 0:
        print(f"Ticket #{ticket:,d}")
    white_numbers = random.sample(range(1,70), 5)
    red_number = random.randint(1,26)

    if is_jackpot(winning_white_numbers, winning_red_number, white_numbers, red_number):
        print(f"Ticket #{ticket} - Jackpot!")

print(f'Winning #s {winning_numbers}')
# print(f'Your #s {users_ticket_numbers}')
# print(f"White matches: {white_matches} - PowerBall Match {red_matches}")

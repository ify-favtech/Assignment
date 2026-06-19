# OBIDIGBO FAVOUR IFECHUKWU
# ID. NUMBER - tr3/std/aim/168
"""Exercise 1 — Your Name, Your Cipher
Topics: Strings · Variables · Loops

Store your full name in a variable.
Write a program that shifts every letter forward by the number of characters in your first name
(wrapping Z → A). Print the encrypted version, then write the reverse function to decrypt it back"""


# Store full name in a variable
full_name = "obidigbo favour ifechukwu"
# Take out the first name and calculate the length
first_name = full_name.split()[1]
shift_value = len(first_name)
# The 26 alphabet letters used for shifting letters
alphabet = "abcdefghijklmnopqrstuvwxyz"

# Using function to encrypt full name.
def encrypt(fullname,shift_value):
    encryption = ""
    for character in fullname:
        if character in alphabet:   
            position = alphabet.index(character)
            newpositon = (position + shift_value) % 26
            encryption += alphabet[newpositon]

        else:
            encryption += character    
    return encryption


# Function to decrypt the encrypted text
def decrypt(fullname,shift_value):
    decryption = ""
    for character in fullname:
        if character in alphabet:
            position = alphabet.index(character)
            newposition = (position - shift_value) % 26
            decryption += alphabet[newposition]

        else:
            decryption += character
    return decryption


# encrypt the full name 
encrypted_value = encrypt(full_name, shift_value)

# decrypt the encrypted name back to the original full name.
decrypted_value = decrypt(encrypted_value, shift_value)
print(encrypted_value)
print(decrypted_value)











"""EXERCISE 6 — CLASS ATTENDANCE TRACKER
TOPICS: SET . LOOPS . CONDITIONS 

Create a set of all students in your class (at least 10 names). 
Then create separate sets for students who attended Monday, Tuesday, and Wednesday.
Use set operations to find who attended all 3 days, who missed at least one, 
who only came once, and who never attended at all."""

# A set containg all students in the class.
All_students = {"Ade", "Ayo", "Obi", "Olu", "Destiny", "Ifee", "Favour", "Aminat", "Chioma", "Kehinde",}
Monday = {"Ade","Ayo","Obi",}
Tuesday = {"Olu","Kehinde","Aminat"}
Wednesday = {"Olu","Favour","Destiny",}
All_3_days = Monday & Tuesday & Wednesday
missed_at_least_one_day = All_students - All_3_days
only_once = set()
for students in All_students:
    count = 0
    # add 1 if the students atteded on Monday, tuesday, and wednesday
    if students in Monday:
     count += 1
    if students in Tuesday:
     count += 1
    if students in Wednesday:
     count += 1
    if count == 1:
    #  if students attendance count is exactly 1, add result to only_once set
     only_once.add(students)
never_attended = All_students - (Monday|Tuesday|Wednesday)
print (f"Students who attended all 3 days:", All_3_days)
print (f"Students who missed at least one day",missed_at_least_one_day)
print (f"Students who only came once:", only_once)
print (f"Students who never attended:", never_attended)










"""Exercise 8 — The Vowel DNA Test
Topics: Strings · Sets · Loops

Combine your full name + your mother's full name + the street you grew up on into one string.
Find: total characters (no spaces), unique letters as a set, vowel percentage,
the most repeated letter, and whether the string contains all 5 vowels."""

# Combining my full name, mothers name, and street into one string
full_name =  "favour obidigbo nkechi obidigbo umumgbede road"
# Remove all spaces from the string
full_name = full_name.replace(" ", "")
print("Total characters:", len(full_name))
# created a set to get only unique characters.
unique_letters = set(full_name)
print("unique leters:", unique_letters)
# define vowwel letters
vowels = "aeiou"
vowel_count = 0
for letter in full_name:
    if letter in vowels:
        vowel_count += 1
 # calculate the percentage of vowels 
vowel_percentage = (vowel_count / len(full_name)) * 100
print("vowel percentage:", vowel_percentage)

# Find the most repeated letter
most_repeated= ""
highest_count = 0
for letter in unique_letters:
    count = full_name.count(letter)
    if count > highest_count:
        highest_count = count
        most_repeated = letter
print("most repeated letter:", most_repeated)
print("number of times:", highest_count)

# Check if all vowels are present
all_vowels = True
for vowel in vowels:
    if vowel not in full_name:
        all_vowels = False
print("contain all 5 vowels:", all_vowels)









"""Exercise 9 — Movie Night Negotiator
Topics: Sets · Lists · Conditions

You and two friends each have a list
of 8 movies you actually want to watch. 
Convert each to a set. Find: movies all three agree on, movies only you want,
movies only two people want (and which two), and the best "compromise pick" ranked by most agreed-upon."""

# list of movies
my_movies = [
    "Avatar", "Titanic", "Avengers", "Frozen",
    "Moana", "Jumanji", "Batman", "Spiderman"
]

friend1_movies = [
    "Avatar", "Titanic", "Black Panther", "Frozen",
    "Moana", "Aquaman", "Batman", "Venom"
]

friend2_movies = [
    "Avatar", "Titanic", "Avengers", "Frozen",
    "Moana", "Hulk", "Batman", "Superman"
]

# convert list to sets
my_movies = set(my_movies)
friend1_movies = set(friend1_movies)
friend2_movies = set(friend2_movies)

movies_all_three_agree_on = my_movies & friend1_movies & friend2_movies
print(f"The movies all three agree on are {movies_all_three_agree_on}")
print(f"movie only me want {my_movies}")

# movies only two people want
movies_only_me_and_my_first_friend_want = my_movies & friend1_movies

movies_only_me_and_my_second_friend_want = my_movies & friend2_movies
movies_only_my_first_friend_and_second_friend_want = friend1_movies & friend2_movies

print(f"The movies only me and my first friend want {movies_only_me_and_my_first_friend_want }")
print(f"The movies only me and my second friend want {movies_only_me_and_my_second_friend_want}")
print(f"movies only my first friend and second friend want {movies_only_my_first_friend_and_second_friend_want}")

movies_all_three_agree_on = list(movies_all_three_agree_on)

print(f"The ranks of the most preferred movies are {movies_all_three_agree_on[0],
                                                     movies_all_three_agree_on[1],
                                                     movies_all_three_agree_on[2],
                                                     movies_all_three_agree_on[3], movies_all_three_agree_on[4]}")











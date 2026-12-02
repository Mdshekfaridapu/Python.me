# Declairing a list
nums = [10, 4,6,18,14, 420]

# Printing the list
print(nums)

# accessing a single value from the list
# indexing starts at 0 from the left
print(nums[0])
print(nums[1])

# indexing starts at -1 from the right
print(nums[-1])
print(nums[-2])

# you can store any type of value in a list
names = ["shohan", 'sagor', 'itvaya']

# you can access the value by indexing and store it in a variable
friend = names[1]

# you can use those values methods to modify the value
# You have to understand the datatype of that value in the list
print(friend.upper())

# ==========================
#          HOMEWORK
# ==========================

# 1. Create a list containing at least five of your favorite foods.
#    Print the entire list, then print the first, middle, and last item
#    using indexing.

foods = ["steamos", "fedora", "archy" "omarchy", "rocky", "ubuntu", "tails", "kali"]  # i no it's not anye foods bou't s it's all my favorite foods like distroy ...that it's.
print(foods)
print(foods[0])
print(foods[3])
print(foods[-1])


# 2. Create a list of your friends' names.
#    Access each name one by one and print it on a separate line.

friend = ["snow", "lana", "dia", "renji_hoffmann", "crimson_srezon", "farid", "noy", "shikanoin_heizou", "orion", "lanamyers.14", "reiner_braun", "pikachu/archi0954", "moana02670", "sno_w_1", "Md.rishat_talukder", ""]
print(friend[0])
print(friend[1])
print(friend[2])
print(friend[3])
print(friend[4])
print(friend[5])
print(friend[6])
print(friend[7])
print(friend[8])
print(friend[9])
print(friend[10])
print(friend[11])
print(friend[12])
print(friend[13])
print(friend[14])

# 3. Pick one name from your friends list, store it in a new variable,
#    and print it in UPPERCASE using a string method.

friends_list = "nafisa_riza_chowdhury"  # She is my own on sister ...!
print(friends_list.upper())
print(f"i'm brcak my sister tuest .{friends_list} i'm sorry sister ... ")

# 4. Create a list of your favorite programming languages or games.
#    Print a short sentence using each item, for example:
#    "I enjoy learning Python."
#    "I enjoy learning JavaScript."

favorite_languages = ["python", "C", "C++", "java", "javascript", "C#", "html"]
print(f"I enjoy learning {favorite_languages[0]}")
print(f"I enjoy learning {favorite_languages[4]}")

# 5. Create a list that contains different data types
#    (for example: a string, an integer, and a float).
#    Print the list and then access each value individually.

data_type = ["shek", "faid", "apu", 1 , 2, 3, 1.1, 232, 2.3]
print(data_type[0])
print(data_type[-1])
print(data_type[4])

# 6. Challenge:
#    Create a list of three movie or book titles.
#    Access one of them, store it in a variable,
#    and print it in Title Case using a string method.

book_list = ["python_crash_course", "Python_distilled", "the_quick_python", "learning_python", "learn_python_visually", "object_oriented_python",]
book = book_list[0]
print(book.title())
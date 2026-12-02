# Declairing a string with single quotes or double quotes
name = 'shek farid apu'

# some usefull methods of strings
print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.title())

# Concatenation
first_name = "shek"
last_name = "farid"
full_name = first_name + " " + last_name
print(full_name)

# f string
first_name = "shek"
last_name = "farid"
marks = 100

full_name = f"Hello, {first_name} {last_name}. \n\tYou got {marks} marks."
print(full_name.title())

# stripping whitespace
name = "             shekfaridapu                     haodfhoawihf        "
print(name.strip())
print(name.lstrip())
print(name.rstrip())

# Only use double quotes or single quotes
# If using single quotes, don't use single quotes inside the string
# Otherwise you have to make a new string from the point where you want to use single quotes
# And concatenate the strings
# wrong_format = 'Hello, to shekfaridapu's you tube channel"
# right_format = "Hello, to shekfaridapu's you tube channel"


# ==========================
#         HOMEWORK
# ==========================

# 1. Create a variable called `name` and store your name in it.
#    Print a greeting message using that variable.
#    Example output:
#    Hello, Itvaya! Welcome to Python.
name = "shek farid apu"
full_name = f"Hello,{name} ! Welcome to Python."
print(full_name)
    

# 2. Create a string variable and print it in:
#    - lowercase
#    - UPPERCASE
#    - Title Case

name = "shek frida apu"
print(name.title())
print(name.upper())
print(name.lower())

# 3. Store your first name and last name in two separate variables.
#    Combine them into a full name and print the result.

first_name = "shek"
last_name = "farid"
end_name = "apu"
full_name = first_name + " " + last_name + " " + end_name
#full_name = f"Welcome to Problem solving world {first_name} {last_name} {end_name}...!"
print(full_name)

# 4. Create an f-string that prints a short student report.
#    Include:
#    - first name
#    - last name
#    - a marks variable
#    Use \n and \t to format the output nicely.

first_name = "shek farid"
last_name = "apu"
marks = 5000
studetn = f"\tHello ,{first_name} {last_name}... \n\tYou got {marks} marks in codeforcs..!"
print(studetn)

# 5. Create a string with extra spaces at the beginning and end.
#    Print the original string, then print it using:
#    - strip()
#    - lstrip()
#    - rstrip()

name = "        shek farid apu        "
print(name)
print(name.rstrip())
print(name.lstrip())
print(name.strip())


# 6. Store your favorite quote in a variable and print it.
#    Also store the author's name in another variable and
#    display both in a single formatted sentence.

quote = " beautifull is better than ugly."
quote1 = " explicit is beter than implicit. "
print(quote,quote1)


""">>> import this
        The Zen of Python, by Tim Peters

        Beautiful is better than ugly.
        Explicit is better than implicit.
        Simple is better than complex.
        Complex is better than complicated.
        Flat is better than nested.
        Sparse is better than dense.
        Readability counts.
        Special cases aren't special enough to break the rules.
        Although practicality beats purity.
        Errors should never pass silently.
        Unless explicitly silenced.
        In the face of ambiguity, refuse the temptation to guess.
        There should be one-- and preferably only one --obvious way to do it.
        Although that way may not be obvious at first unless you're Dutch.
        Now is better than never.
        Although never is often better than *right* now.
        If the implementation is hard to explain, it's a bad idea.
        If the implementation is easy to explain, it may be a good idea.
        Namespaces are one honking great idea -- let's do more of those!"
"""
# 7. Create a string that contains an apostrophe (') correctly.
#    Try using both single quotes and double quotes, and
#    observe which one works without escaping the character.

apostrophe =  "If the implementation is hard to explain, it's a bad idea.' If the impementation is easy to explain , it may be good idea."
print(apostrophe)
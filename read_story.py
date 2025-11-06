# This script reads the content of my_story.txt and prints it.

try:
    with open("my_story.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: my_story.txt not found. Make sure the file is in the same directory as the script.")

# Day 1 Lab - hello.py
# Your first Python program!
#
# To run it, open the terminal in this folder and type:
#   uv run hello.py


course = "Engineering AI Agents"
days = 60
products = ["Clause", "SAI Code"]

name = input("What is your name? ").strip()

if not name:
    name = "future AI engineer"

print(f"Welcome, {name}!")
print(f"In the next {days} days of {course}, you will build {len(products)} products:")
for product in products:
    print(f"  - {product}")

if days > 30:
    print("That's a lot of building, so we'll start small. Today, you just run code.")
else:
    print("Short sprint. Let's go!")

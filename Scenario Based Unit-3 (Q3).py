import csv
import re

with open("books.csv", "r") as file:
    reader = csv.DictReader(file)
    books = list(reader)

print("\nAll Book Details:")
for book in books:
    print(book)

keyword = input("\nEnter book title keyword: ")

pattern = re.compile(r"^" + re.escape(keyword), re.IGNORECASE)

print("\nMatching Books:")

found = False

for book in books:
    if pattern.search(book["Title"]):
        print(book)
        found = True

if not found:
    print("No matching books found.")

# book management system
print('''
****** Book Management System ******
1. To Add the Book use command "ADD title, Author"
2. To Remove the book use command "REMOVE title"
3. To Search the book use command "SEARCH title"
4. To list the book use command "SHOW"
5. To exit the program use command "EXIT"
''')

# empty list to store the book details
books = []

while True:
    user_input = input("Enter the command: ")

    #add feature
    if user_input.startswith("ADD ") and "," in user_input:
        title, author = user_input[4:].split(",",1)

        book = {"title": title.strip(), "author": author.strip()}

        # checking validtion
        if not book["title"] or not book["author"]:
            print("Invalid input. Please use command Add title, Author_name \n")

        elif book in books:
            print("Book already exits \n")

        else:
            books.append(book)
            print("Book Added successfully \n")

    #remove feature
    elif user_input.startswith("REMOVE"):
        title = user_input[7:].strip()

        for book in books:
            if book["title"].lower() == title.lower():
                books.remove(book)
                print("Book removed successfully\n")
                break

        else:
            print("Book not found\n")

    # search feature
    elif user_input.startswith("SEARCH"):
        title = user_input[7:].strip()

        for book in books:
            if book["title"].lower() == title.lower():
                print(f"Book found: {book['title']} by {book['author']}\n")
                break

        else:
            print("Book not found\n")

    # List all books
    elif user_input == "SHOW":
        if not books:
            print("No books in the collection\n")

        else:
            print("\n****** Book Collection ******")

            for book in books:
                print(f"{book['title']} by {book['author']}")

            print(f"Total books: {len(books)}\n")

    # Exit feature
    elif user_input == "EXIT":
        print("Thank you for using the Book Management System!")
        break

    else:
        print("Invalid input. Please check the command properly and see the reference above\n")

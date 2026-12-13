#GROUP 1 DATA STRUCTURES & ALGORITHM


books = []
def add_book():
    title = input("Enter the title of the book: ")
    author = input("Enter the author of the book: ")
    year = input("Enter the year of publication: ")

    books.append({"title": title, "author": author, "year": year})
    print("Book added successfully")




def view_books():
    if len(books) == 0:
        print("No books available.")
    else:
        print("Books in the library:")
        for i, book in enumerate(books, start=1):
            print(f"{i}. Title: {book['title']}, Author: {book['author']}, Year: {book['year']}")



def update_book():
    if len(books) == 0:
        print("No books available to update.")
        return


    view_books()
    try:
        index = int(input("Enter the number of the book to update: ")) - 1
        if 0 <= index < len(books):
            print("Enter new details (press Enter to keep current):")
            new_title = input(f"Title [{books[index]['title']}]: ").strip() or books[index]['title']
            new_author = input(f"Author [{books[index]['author']}]: ").strip() or books[index]['author']
            new_year = input(f"Year [{books[index]['year']}]: ").strip() or books[index]['year']


            books[index] = {"title": new_title, "author": new_author, "year": new_year}
            print("Book updated successfully.")
        else:
            print("Invalid book number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_book():
    if len(books) == 0:
        print("No books available to delete.")
        return


    view_books()
    try:
        index = int(input("Enter the number of the book to delete: ")) - 1
        if 0 <= index < len(books):
            deleted_book = books.pop(index)
            print(f"Book '{deleted_book['title']}' deleted successfully.")
        else:
            print("Invalid book number.")
    except ValueError:
        print("Please enter a valid number.")      



while True:
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. View Books")
    print("3. Update Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")



    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        update_book()
    elif choice == '4':
        delete_book()
    elif choice == '5':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")

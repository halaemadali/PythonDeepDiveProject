from library import (
    Book,
    BookNotAvailableError,
    BookNotFoundError,
    DuplicateEntryError,
    Library,
    Member,
    MemberNotFoundError,
    load_library,
    save_library,
)

DATA_FILE = "library.json"


def print_menu():
    print(
        """
1. Add book
2. Remove book
3. Add member
4.remove member
5. Search books
6. List all books
7. Borrow book
8. list borrowed books for member
9. Return book
10.Save library
11.available books
12.most borrowed
13.exit
"""
    )

def get_input(s):
    while(type):
        value =input(s).strip()
        if value is None :
            return

        return value


    
def main():
    library = Library()
    load_library(library, DATA_FILE)

    while True:
        print_menu()
        choice = input("Choose an option: ")

        try:
            if choice == "1":
                title = get_input("Title: ")
                author = get_input("Author: ")
                isbn = get_input("ISBN: ")
                library.add_book(Book(title, author, isbn))

            elif choice == "2":
                isbn = get_input("ISBN to remove: ")
                library.remove_book(isbn)

            elif choice == "3":
                name = get_input("Member name: ")
                member_id = get_input("Member ID: ")
                library.add_member(Member(name, member_id))

            elif choice == "4":
                id = get_input("id to remove: ")
                library.remove_member(id)

            elif choice == "5":
                keyword = get_input("Search keyword: ")
                results = library.search_books(keyword)
                for book in results:
                    print("-", book)

            elif choice == "6":
                for book in library.list_books():
                    print("-", book)

            elif choice == "7":
                id = get_input("id : ")
                library.list_borrowed_books(id)
                

            
            elif choice == "8":
                member_id = get_input("Member ID: ")
                isbn = get_input("ISBN: ")
                library.borrow_book(member_id, isbn)

            elif choice == "9":
                member_id = get_input("Member ID: ")
                isbn = get_input("ISBN: ")
                library.return_book(member_id, isbn)

            elif choice == "10":
                save_library(library, DATA_FILE)
                print("Library saved.")


            elif choice == "11":
                print(library.available_books())

            elif choice == "12":
                  library.most_borrowed_book()

            elif choice == "13":
                            save_library(library, DATA_FILE)
                            print("Goodbye!")
                            break
            

            else:
                print("Invalid option, please choose 1–9.")

        except (
            BookNotFoundError,
            MemberNotFoundError,
            BookNotAvailableError,
            DuplicateEntryError,
        ) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()

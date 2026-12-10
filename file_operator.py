import os


class JournalManager:
    def __init__(self, filename="journal.txt"):
        if not filename.endswith(".txt"):
            raise ValueError("Invalid file type. Only .txt files are supported.")
        self.filename = filename

    def _create_file_if_missing(self):
        try:
            file = open(self.filename, "x")
            try:
                pass
            finally:
                file.close()
        except FileExistsError:
            pass

    def add_entry(self, entry_text):
        cleaned_entry = entry_text.strip()
        if not cleaned_entry:
            print("\n[!] Error: Journal entry cannot be empty.")
            return

        formatted_entry = f"{cleaned_entry}\n\n"

        try:
            if not os.path.exists(self.filename):
                self._create_file_if_missing()

            file = open(self.filename, "a")
            try:
                file.write(formatted_entry)
            finally:
                file.close()

            print("\n[+] Entry added successfully!")
        except PermissionError:
            print("\n[!] Error: Permission denied. Unable to write to the journal file.")
        except OSError as err:
            print(f"\n[!] Error: Could not save the entry ({err}).")

    def view_entries(self):
        try:
            file = open(self.filename, "r")
            try:
                content = file.read().strip()
            finally:
                file.close()

            if not content:
                print("\n[i] No journal entries found. Start by adding a new entry!")
                return

            print("\n+========================================+")
            print("|          YOUR JOURNAL ENTRIES          |")
            print("+========================================+")
            print(content)
            print("------------------------------------------")
        except FileNotFoundError:
            print("\n[!] Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("\n[!] Error: Permission denied. Unable to read the journal file.")
        except Exception as err:
            print(f"\n[!] An unexpected error occurred: {err}")

    def search_entries(self, keyword):
        query = keyword.strip()
        if not query:
            print("\n[!] Error: Search keyword cannot be empty.")
            return

        try:
            file = open(self.filename, "r")
            try:
                content = file.read().strip()
            finally:
                file.close()

            if not content:
                print("\n[i] No journal entries found. Start by adding a new entry!")
                return

            entries = content.split("\n\n")
            matches = [entry for entry in entries if query.lower() in entry.lower()]

            if matches:
                print("\n+========================================+")
                print("|            MATCHING ENTRIES            |")
                print("+========================================+")
                print("\n\n".join(matches))
                print("------------------------------------------")
            else:
                print(f"\n[i] No entries were found for the keyword: {query}.")
        except FileNotFoundError:
            print("\n[!] Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("\n[!] Error: Permission denied. Unable to search the journal file.")
        except Exception as err:
            print(f"\n[!] An unexpected error occurred: {err}")

    def delete_entries(self):
        confirmation = input("\n[?] Are you sure you want to delete all entries? (yes/no): ").strip().lower()

        if confirmation != "yes":
            print("\n[i] Deletion cancelled.")
            return

        try:
            if not os.path.exists(self.filename):
                raise FileNotFoundError

            file = open(self.filename, "w")
            try:
                file.write("")
            finally:
                file.close()

            os.remove(self.filename)
            print("\n[+] All journal entries have been deleted.")
        except FileNotFoundError:
            print("\n[i] No journal entries to delete.")
        except PermissionError:
            print("\n[!] Error: Permission denied. Unable to delete the journal file.")
        except Exception as err:
            print(f"\n[!] An unexpected error occurred: {err}")


def display_banner():
    print("+========================================+")
    print("|     PERSONAL JOURNAL MANAGER           |")
    print("+========================================+")


def display_menu():
    print("\n+----------------------------------------+")
    print("|              MAIN MENU                 |")
    print("+----------------------------------------+")
    print("|  1. Add a New Entry                    |")
    print("|  2. View All Entries                   |")
    print("|  3. Search for an Entry                |")
    print("|  4. Delete All Entries                 |")
    print("|  5. Exit                               |")
    print("+----------------------------------------+")


def main():
    manager = JournalManager("journal.txt")
    display_banner()

    while True:
        display_menu()
        try:
            choice = input("\n>> Enter your choice (1-5): ").strip()

            if choice == "1":
                entry = input("\n>> Enter your journal entry:\n")
                manager.add_entry(entry)
            elif choice == "2":
                manager.view_entries()
            elif choice == "3":
                keyword = input("\n>> Enter a keyword to search: ")
                manager.search_entries(keyword)
            elif choice == "4":
                manager.delete_entries()
            elif choice == "5":
                print("\n+========================================+")
                print("|  Thank you for using Journal Manager!  |")
                print("|                Goodbye!                |")
                print("+========================================+")
                break
            else:
                print("\n[!] Invalid option. Please select a valid option from the menu.")
        except KeyboardInterrupt:
            print("\n\n[!] Program interrupted. Goodbye!")
            break


main()

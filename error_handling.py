# error_handling_lab.py

def read_file_with_error_handling():
    # Step 1: Ask user for filename
    filename = input("Enter the filename you want to read: ")

    try:
        # Step 2: Try to open and read the file
        with open(filename, "r", encoding="utf-8", errors="ignore") as file:
            content = file.read()
            print("\n📖 File Content:")
            print(content)

    # Step 3: Handle errors
    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the function
read_file_with_error_handling()

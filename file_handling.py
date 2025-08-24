#File Read & Write Challenge 🖋️: Create a program that
# reads a file and writes a modified version to a new file.

try:
    # Step 1: Open and read the original file
    with open("readme.md", "r", encoding="utf-8", errors="ignore") as infile:
        content = infile.read()
        print("📖 Original File Content:")
        print(content)

    # Step 2: Modify the content (append text)
    modified_content = content + "\nwelcome to PLP"

    # Step 3: Write the modified content into a new file
    with open("output.md", "w", encoding="utf-8", errors="ignore") as outfile:
        outfile.write(modified_content)

    # Step 4: Read from the new file and print it
    with open("output.md", "r", encoding="utf-8", errors="ignore") as outfile:
        print("\n✅ Modified File Content (saved in 'output.md'):")
        print(outfile.read())

except FileNotFoundError:
    print("❌ Error: 'readme.md' was not found.")
except PermissionError:
    print("❌ Error: You don’t have permission to read/write files here.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")


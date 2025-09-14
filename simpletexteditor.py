def replace_text():
    replace_text = input("Enter the word that you want to replace: ").strip().lower()
    with open(filename, "r") as f:
        content = f.read()
    if replace_text in content.lower():
        new_text = input("Enter the new word: ").strip()
        updated_content = content.replace(replace_text, new_text)
        with open(filename, "w") as f:
            f.write(updated_content)


filename = input("Enter a filename: ").strip()

try:
    with open(filename, "r") as f:
        content = f.read()
        print(content if content else "Files Empty")
except FileNotFoundError:
    print("A file is not found. Creating a new one")
    content = ""
    
    
print("\nStart typing your text. Type 'SAVE' on a new line to save and exit.\n")

new_lines = []
user_choice = input("Do you want to overwrite or append new text to the existing file or replace a text (O/A/R): ").strip().upper()
if user_choice == "A":
    while True:
        line = input()
        if line.strip().upper() == 'SAVE':
            break
        new_lines.append(line)
    updated_content = content + ("\n" if content else "") + "\n".join(new_lines)
    with open(filename, "w") as f:
        f.write(updated_content)
    print(f"\n✅ File '{filename}' saved successfully!")
elif user_choice == "O":
    while True:
        line = input()
        if line.strip().upper() == 'SAVE':
            break 
        new_lines.append(line)
    with open(filename, "w") as f:
        f.write("\n".join(new_lines))
    print(f"\n✅ File '{filename}' saved successfully!")
elif user_choice == "R":
    replace_text()
else:
    print("Invalid choice. Please choose 'O' to overwrite or 'A' to append.")
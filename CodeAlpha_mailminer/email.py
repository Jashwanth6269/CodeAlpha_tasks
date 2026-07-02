import re
import os

def extract_emails(input_file, output_file):
    print("Current Folder:", os.getcwd())

    try:
        with open(input_file, "r") as file:
            text = file.read()

        emails = re.findall(
            r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
            text
        )

        with open(output_file, "w") as file:
            for email in emails:
                file.write(email + "\n")

        print(f"\nFound {len(emails)} email(s).")
        print(f"Saved to {output_file}")

        if emails:
            print("\nExtracted Emails:")
            for i, email in enumerate(emails, start=1):
                print(f"{i}. {email}")

    except FileNotFoundError:
        print(f"\nError: '{input_file}' not found.")
        print("Make sure input.txt is in the same folder as this Python file.")

# Run the program
extract_emails("file\\input.txt", "emails.txt")
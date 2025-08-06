import re

def extract_emails(text):
    """Extract all email addresses using regex."""
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    return re.findall(pattern, text)

def main():
    input_file = 'input.txt'
    output_file = 'emails_found.txt'

    try:
        with open(input_file, 'r', encoding='utf-8') as file:
            content = file.read()

        emails = extract_emails(content)

        if emails:
            print("✅ Emails found:")
            for email in emails:
                print(email)

            with open(output_file, 'w', encoding='utf-8') as out:
                for email in emails:
                    out.write(email + '\n')

            print(f"\n📁 Emails saved to '{output_file}'")
        else:
            print("❌ No emails found in the file.")

    except FileNotFoundError:
        print(f"❌ File '{input_file}' not found. Please create it with some text.")

if __name__ == "__main__":
    main()

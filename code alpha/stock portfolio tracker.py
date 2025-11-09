import re
import os # Included for good practice, though not strictly needed for the core logic
           # (it helps with checking if files exist or generating dummy data)

# --- Setup: Create a dummy input file for testing ---
def create_dummy_input(filename="input.txt"):
    """Creates a sample text file with various data, including emails."""
    content = """
    Contact List:
    Please reach out to support@example.com for help.
    Marketing is handled by jane.doe@corp.net. 
    My personal email is user123@mail-provider.org.
    The address list is long: test@123.co, another.user@domain.info. 
    This is not an email: just.text@
    """
    with open(filename, 'w') as f:
        f.write(content.strip())
    print(f"Created sample input file: '{filename}'")

# --- Core Automation Function ---
def extract_emails(input_filename="input.txt", output_filename="emails_output.txt"):
    """Reads a file, extracts emails using regex, and writes them to a new file."""

    # 1. Define the Regular Expression (re)
    # This pattern looks for:
    # [1+ characters, letters/numbers/./-/+] @ [1+ characters, letters/numbers/-] . [2+ letters]
    email_regex = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    
    try:
        # 2. File Handling: Read the input file
        with open(input_filename, 'r') as infile:
            content = infile.read()

        # 3. Extraction using re.findall()
        # Find all occurrences of the email pattern in the file content
        found_emails = re.findall(email_regex, content)
        
        # Use a set to ensure only unique email addresses are saved
        unique_emails = sorted(list(set(found_emails)))

        if not unique_emails:
            print("No email addresses found in the file.")
            return

        # 4. File Handling: Write the unique emails to the output file
        with open(output_filename, 'w') as outfile:
            for email in unique_emails:
                outfile.write(email + '\n')
        
        print(f"\n✅ Success! Extracted {len(unique_emails)} unique email addresses.")
        print(f"Results saved to: '{output_filename}'")
        
    except FileNotFoundError:
        print(f"Error: Input file '{input_filename}' not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# --- Execution ---
if __name__ == "__main__":
    create_dummy_input()
    extract_emails()
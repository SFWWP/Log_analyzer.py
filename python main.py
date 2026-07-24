import os


def analyze_log(file_path):
    errors = []

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                line_lower = line.lower()
                # Case-insensitive search for critical keywords
                if "error" in line_lower or "failed" in line_lower or "exception" in line_lower:
                    errors.append(line.strip())

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return

    # Display results
    if errors:
        print("Errors found in log:")
        for error in errors:
            print(error)
    else:
        print("No errors found in log.")


if __name__ == "__main__":
    analyze_log('servidor.log')

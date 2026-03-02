import os
import gzip

#ADD YOUR NAME/FILE DIRECTORY
LOG_DIRECTORY = r"C:\Users\YOURNAME\AppData\Roaming\.minecraft\logs"

#ADD YOUR SEARCH TERM
SEARCH_TERM = "SEARCHTERM"

def search_logs():
    found_any = False
    for filename in os.listdir(LOG_DIRECTORY):
        # Only check .log.gz files
        if filename.endswith(".log.gz"):
            file_path = os.path.join(LOG_DIRECTORY, filename)
            try:
                with gzip.open(file_path, "rt", errors="ignore") as f:
                    for line_number, line in enumerate(f, 1):
                        if SEARCH_TERM.lower() in line.lower():
                            print(f"\nMatch found in {filename} at line {line_number}:")
                            print(line.strip())
                            found_any = True
            except Exception as e:
                print(f"Error reading {filename}: {e}")
    if not found_any:
        print(f"No matches found for '{SEARCH_TERM}'.")
if __name__ == "__main__":
    search_logs()
import os

def count_words_in_file(file_path):
    print(f"--- 📖 Reading File: {file_path} ---")
    
    try:
        
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
            
            words = content.split()
            word_count = len(words)
            
            print(f"✅ Success! Total words found: {word_count}")
            return word_count

    except FileNotFoundError:
        print(f"❌ Error: The file '{file_path}' was not found. Check the path again.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    
    test_filename = "prashun_notes.txt"
    with open(test_filename, "w") as f:
        f.write("Hello! I am Prashun. I am going for my Masters in Computer Science.")

    count_words_in_file(test_filename)

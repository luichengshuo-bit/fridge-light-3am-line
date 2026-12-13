import os

SENTENCE = 'Pepperoni slice, "Medicinal carbs," Mom gets blamed, and my bulb outlives your enamel.'

def main():
    target_dir = "/output"
    target_path = os.path.join(target_dir, "entry.txt")
    
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (PermissionError, OSError):
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()

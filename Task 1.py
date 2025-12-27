try:
    with open("sample.txt", "r") as file:
        print("Reading file content:")
        lines = file.readlines()
        count=1
        for line in lines:
            print(f"Line {count}: {line}")
            count+=1

except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")

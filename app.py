try: 
    with open("app.log","r") as log_file:
        for line in log_file:
            if "ERROR" in line:
                print(line.strip()) 

except FileNotFoundError:
    print("File not found")
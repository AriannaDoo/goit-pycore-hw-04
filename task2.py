def get_cats_info(path):
    try:
        cats_info = []
        
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                id, name, age = line.split(",") 

                id = id.replace(" ", "")
                
                cat_dict = {
                    "id": id.strip(),
                    "name": name.strip(),
                    "age": age.strip()
                }
                cats_info.append(cat_dict)
            return cats_info
                
                
    except FileNotFoundError:
        print("Error: File Not Found")
        return []
    except ValueError:
        print("Error: Invalid data format in file")
        return []
 
if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")
    print(cats_info)
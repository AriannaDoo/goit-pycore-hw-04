def total_salary(path):
    try:
        total = 0
        count = 0
        
        with open(path, encoding="utf-8") as file:
            for line in file:
                name,salary = line.strip().split(",")
                total += int(salary)
                count += 1
        average = total / count if count > 0 else 0
        return total, average
    except FileNotFoundError:
        print("Error: File Not Found")
        return 0,0
    except ValueError:
        print("Error: Invalid data format in file")
        return 0,0
    
if __name__ == "__main__":
    total, average = total_salary("salary_file.txt")
    print(f"Total salary: {total}, Average salary: {average}")
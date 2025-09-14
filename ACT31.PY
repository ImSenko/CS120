def main():
    hours_list = get_hours()
    income  = pay * sum(hours_list)
    print(income)
    total_pay = 0
    for i in range (len(hours_list)):
        emp_pay = hours_list[i]*pay
        total_pay += emp_pay
        print(f"Gross pay for employee {i+1} is {emp_pay:.2f} ")
    return total_pay
pay = float(input(f"Enter in the hourly wage:"))

def get_hours():
    hours = []
    while True:
        emp_work =input("Please enter in the hours worked for employee q to quit: ")
        if emp_work == "q":
            break
        else:
            hours.append(float(emp_work))
    return hours

main()
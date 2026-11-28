import math


def validate_non_negative(value, field_name):
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(field_name + " must be a number.")

    if math.isfinite(number) == False or number < 0:
        raise ValueError(field_name + " cannot be negative.")
    return number


class Employee:
    def __init__(self, employee_id, name):
        if not isinstance(employee_id, str) or employee_id.strip() == "":
            raise ValueError("Employee ID cannot be blank.")
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Employee name cannot be blank.")

        self.employee_id = employee_id.strip()
        self.name = name.strip()

    def display_info(self):
        return self.name + " (ID: " + self.employee_id + ")"

    def calculate_pay(self):
        raise NotImplementedError("Each employee type must calculate its own pay.")


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, monthly_salary, bonus):
        super().__init__(employee_id, name)
        self.__monthly_salary = validate_non_negative(monthly_salary, "Monthly salary")
        self.__bonus = validate_non_negative(bonus, "Bonus")

    @property
    def monthly_salary(self):
        return self.__monthly_salary

    @property
    def bonus(self):
        return self.__bonus

    def calculate_pay(self):
        return self.__monthly_salary + self.__bonus


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, hourly_rate, hours_worked):
        super().__init__(employee_id, name)
        self.__hourly_rate = validate_non_negative(hourly_rate, "Hourly rate")
        self.__hours_worked = validate_non_negative(hours_worked, "Hours worked")

    @property
    def hourly_rate(self):
        return self.__hourly_rate

    @property
    def hours_worked(self):
        return self.__hours_worked

    def calculate_pay(self):
        return self.__hourly_rate * self.__hours_worked


def print_payroll(employees):
    total_payroll = 0

    for employee in employees:
        employee_pay = employee.calculate_pay()
        print(
            employee.display_info()
            + " | Pay: Rs. " + format(employee_pay, ",.2f")
        )
        total_payroll = total_payroll + employee_pay

    print("Total payroll: Rs. " + format(total_payroll, ",.2f"))
    return total_payroll


def demonstrate_validation():
    zero_bonus_employee = FullTimeEmployee("FT-002", "Bonus Test", 50000, 0)
    print(
        "Zero bonus accepted: Rs. "
        + format(zero_bonus_employee.calculate_pay(), ",.2f")
    )

    try:
        PartTimeEmployee("PT-002", "Rate Test", -800, 20)
    except ValueError as error:
        print("Negative hourly rate rejected: " + str(error))


def main():
    employees = [
        FullTimeEmployee("FT-001", "Ali", 50000, 5000),
        PartTimeEmployee("PT-001", "Sara", 800, 20),
    ]

    print_payroll(employees)
    demonstrate_validation()


if __name__ == "__main__":
    main()

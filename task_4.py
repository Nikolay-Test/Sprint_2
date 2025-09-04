class EmployeeSalary:
    hourly_payment = 400
    
    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name, hours=None, rest_days=None, email=None):
        if hours is None and rest_days is not None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours=None, rest_days=None, email=None):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment
    
    def salary(self):
        if self.hours is None:
            raise ValueError("Часы работы не указаны и не могут быть рассчитаны")
        return self.hours * self.hourly_payment
    
# Создание объекта с известными часами
employee1 = EmployeeSalary("Рогов", hours=40, email="rogov11@gmail.com")
print(f"Зарплата: {employee1.salary()}")

# Создание через get_hours с расчетом часов по выходным
employee2 = EmployeeSalary.get_hours("Никишин", rest_days=2)
print(f"Часы: {employee2.hours}")
print(f"Зарплата: {employee2.salary()}")

# Создание через get_email с генерацией email
employee3 = EmployeeSalary.get_email("Алексадров", hours=35)
print(f"Email: {employee3.email}")

# Изменение почасовой ставки
EmployeeSalary.set_hourly_payment(600)
print(f"Новая зарплата: {employee1.salary()}")
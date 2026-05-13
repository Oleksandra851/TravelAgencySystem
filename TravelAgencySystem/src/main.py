# 1. Патерн Singleton (Одинак) для Бази Даних
class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            print("З'єднання з базою даних встановлено (Singleton).")
        return cls._instance

# 2. Патерн Factory Method (Фабричний метод) для Користувачів
class User:
    def get_role(self): pass

class Client(User):
    def get_role(self): return "Клієнт"

class Manager(User):
    def get_role(self): return "Менеджер"

class UserFactory:
    @staticmethod
    def create_user(role_type):
        if role_type == "client": return Client()
        if role_type == "manager": return Manager()
        return None

# 3. Патерн State (Стан) для Бронювання
class BookingState:
    def handle(self): pass

class NewBooking(BookingState):
    def handle(self): return "Статус: Нове бронювання. Очікуємо оплату."

class ConfirmedBooking(BookingState):
    def handle(self): return "Статус: Підтверджено. Квитки готові."

class Booking:
    def __init__(self):
        self.state = NewBooking()

    def set_state(self, state):
        self.state = state

    def check_status(self):
        print(self.state.handle())

# --- ДЕМОНСТРАЦІЯ РОБОТИ ---
if __name__ == "__main__":
    # Перевірка Singleton
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    
    # Перевірка Factory
    factory = UserFactory()
    user = factory.create_user("client")
    print(f"Створено користувача з роллю: {user.get_role()}")

    # Перевірка State
    my_trip = Booking()
    my_trip.check_status()
    my_trip.set_state(ConfirmedBooking())
    my_trip.check_status()
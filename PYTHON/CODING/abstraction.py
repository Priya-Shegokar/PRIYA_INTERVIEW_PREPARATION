
# ============================= polymorphism is a real time eg ================================================
# Polymorphism (Same Method, Different Behavior)
# 🔹 Definition: One method or function behaves differently for different objects.
# 🔹 Example: A person behaves differently at home and at work (same person, different behavior).

# why Polymorphism
# ✅ Single Function (notify_user) Works with Different Objects
# ✅ Flexible & Scalable: We can add new notification types (e.g., WhatsApp) without modifying notify_user
# ✅ Follows Open-Closed Principle: This means that we should not modify existing code when adding new features.

# Step 1: Define a common interface (Parent Class)
# class Notification:
#     def send_notification(self, message):
#         raise NotImplementedError("Subclasses must implement this method")

# class EmailNotification(Notification):
#     def send_notification(self, message):
#         print(f"📧 Sending Email: {message}")
#
# class SMSNotification(Notification):
#     def send_notification(self, message):
#         print(f"📩 Sending SMS: {message}")
#
# # Step 3: Using Polymorphism - Call the same method on different objects
# def notify_user(notification: Notification, message: str):
#     notification.send_notification(message)
#
# # Step 4: Instantiate different objects and call the function
# email = EmailNotification()
# sms = SMSNotification()
#
# notify_user(email, "Your order has been shipped!")  # 📧 Sending Email: Your order has been shipped!
# notify_user(sms, "Your OTP is 123456")  # 📩 Sending SMS: Your OTP is 123456

# ================================================================================================================

# ======== encapsulation real time eg ====================
# Encapsulation (Data Protection or data security)
# 🔹 Definition: Restricting direct access to data to protect it from accidently modification in data.
# 🔹 Example: A bank account hides its balance and only allows deposits/withdrawals through secure methods.

# class BankAccount:
#     def __init__(self, account_number, balance):
#         self.account_number = account_number  # Public Attribute
#         self.__balance = balance  # Private Attribute (Encapsulated)
#
#     def deposit(self, amount):
#         self.__balance += amount
#         print(f"Deposited: {amount}. New Balance: {self.__balance}")
#
#     def withdraw(self, amount):
#         self.__balance -= amount
#         print(f"Withdrawn: {amount}. Remaining Balance: {self.__balance}")
#
#     def get_balance(self):
#         return f"Your account balance is {self.__balance}"
#
# # Creating a bank account object
# account = BankAccount("123456789", 5000)
#
# # Using public methods to interact with private balance
# account.deposit(1000)  # ✅ Deposited: $1000. New Balance: $6000
# account.withdraw(2000)  # ✅ Withdrawn: $2000. Remaining Balance: $4000
#
# # Accessing balance safely
# print(account.get_balance())  # ✅ Your account balance is $4000

# Trying to access the private variable directly (Not Allowed)
# print(account.__balance)  # ❌ AttributeError: 'BankAccount' object has no attribute '__balance'

# Python name-mangling (Advanced Users)
# print(account._BankAccount__balance)  # ⚠️ Not recommended, but possible

# ================================================================================================================

# ============= Abstraction class real time eg =============
# 🔹 Definition: Hiding unnecessary details and showing only relevant information.
# 🔹 Example: We use an ATM to withdraw money without knowing how it processes
# the transaction internally.

# Why Use @abstractmethod Here?
# ✅ Ensures all payment methods have process_payment()
# ✅ Prevents incomplete implementations (e.g., forgetting to define process_payment())
# ✅ Makes the system flexible – we can add new payment methods without modifying existing code

# from abc import ABC, abstractmethod
# class PaymentGateway(ABC):
#     @abstractmethod
#     def process_payment(self, amount):
#         """Every payment method must implement this method."""
#         pass
# class CreditCardPayment(PaymentGateway):
#     def process_payment(self, amount):
#         print(f"Processing credit card payment of ${amount}")
# class PayPalPayment(PaymentGateway):
#     def process_payment(self, amount):
#         print(f"Processing PayPal payment of ${amount}")
# class UPIPayment(PaymentGateway):
#     pass
#
# payment_method = CreditCardPayment()
# payment_method.process_payment(100)  # ✅ Output: Processing credit card payment of $100
#
# payment_method = PayPalPayment()
# payment_method.process_payment(50)  # ✅ Output: Processing PayPal payment of $50
#
# payment_method = UPIPayment() #TypeError: Can't instantiate abstract class UPIPayment with abstract methods process_payment

# IMP eg: user.save()  # this is the best eg because here we are not writing the sql query to save into db
# we are showing the just relevant information and hide .save() method how actually its work or any inbult python
# method we dont know how its work which algorithm they are used internally.

# =============== Composition (Has-A Relationship) ======================================
# ✅ Definition: Composition means one class contains an object of another class instead of inheriting from it.
# ✅ Example: A car "has a" engine, but a car is not an engine.

# 🔹 Inheritance (IS-A) → "A Dog is an Animal."
# 🔹 Composition (HAS-A) → "A Car has an Engine."

# Why Use Composition?
# 🔹 Flexible: A class can use multiple objects without rigid inheritance.
# 🔹 Better Code Reusability: We can replace or change objects easily.
# 🔹 Avoids Deep Inheritance: Prevents complex hierarchies that are hard to manage.

# class Engine:
#     def start(self):
#         return "Engine started"
#
# # Car class contains an Engine object (Composition)
# class Car:
#     def __init__(self):
#         self.engine = Engine()  # Car HAS-A Engine
#
#     def start_car(self):
#         return self.engine.start()  # Using Engine's method
#
# # Create a Car object
# my_car = Car()
# print(my_car.start_car())  # ✅ Output: Engine started

# =============================================================================================
# ======================== SOLID PRINCIPLE ===================================================
# SOLID PRINCIPLE : The SOLID principles are a set of five design principles that help to make
# clean code, maintainable, scalable, and testable. These principles are commonly used in OOPs.

# 1. Single Responsibility Principle (SRP):
# Good practice: Separate classes should have single responsibility so it should not be
# handlle multiple responsibility like payment and notification.

# class PaymentGateway:
#     def process_payment(self, amount):
#         print(f"Processing payment of ${amount}")

# class NotificationService:
#     def send_email(self, email, message):
#         print(f"Sending email to {email}: {message}")

# payment = PaymentGateway()
# notification = NotificationService()
# payment.process_payment(100)
# notification.send_email("customer@example.com", "Your payment successful")

# 2.=========================== Open/Closed Principle (OCP) ===================================:
# Defination : Classes should be open for extension (is like add new feature)
# but closed for existing code modification.
# eg : Polymorphism eg.

# ================================================================================================
# 3. Liskov Substitution Principle (LSP):

# Bad practice: Subclass breaking the behavior of a  Baseclass.
# Good practice: Subclass should be able to replace its base class (parent class) without breaking the behavior of a  Baseclass.

# bad eg :
# class User:
#     def login(self):
#         return "User logged in"
# class AdminUser(User):
#     def login(self):
#         return "Admin logged in with extra privileges"
#
# class GuestUser(User):  # ❌ Wrong Inheritance
#     def login(self):
#         print('calling login===>')
#         raise Exception("Guest users cannot log in!")
#
# def authenticate_user(user: User):
#     print(user.login())
#
# authenticate_user(AdminUser())  # ✅ Works
# authenticate_user(GuestUser()) # Breaks the system because it call the login method which is wrong

# =========================================  good practice eg ============================================================
# from abc import ABC, abstractmethod
#
# class User(ABC):        # Base class for all users
#     @abstractmethod
#     def login(self):
#         pass
#
# class RegularUser(User):
#     def login(self):
#         print("Regular user logged in.")
#
# class AdminUser(User):
#     def login(self):
#         print("Admin user logged in with 2FA.")
#
# class GuestUser:  # Guest users don't require login
#     def browse_as_guest(self):
#         print("Guest user browsing without login.")
#
# def authenticate_user(user: User):
#     user.login()  # Works only for authenticated users
#
# def allow_guest_browsing(guest: GuestUser):
#     guest.browse_as_guest()
#
# regular = RegularUser()
# admin = AdminUser()
# guest = GuestUser()
#
# authenticate_user(regular)  # ✅ Regular user logged in
# authenticate_user(admin)    # ✅ Admin user logged in with 2FA
# allow_guest_browsing(guest) # ✅ Guest user browsing without login

# =============================== end ===========================================
# 4️⃣ I - Interface Segregation Principle (ISP)

# ✅ A class should not be forced to implement methods if it is not usable.
# bad eg : DigitalProduct is forced to implement ship() even though it's not shippable:
# good eg : Separte interfaces for shippable and downloadable products

# bad eg
# class Product:
#     def ship(self):
#         pass
# class PhysicalProduct(Product):
#     def ship(self):
#         print("Shipping physical product.")
# class DigitalProduct(Product):
#     def ship(self):            # digital product does not required ship method
#         raise Exception("Digital products cannot be shipped!")  # 🚨 Violates ISP
# def ship_product(product: Product):
#     product.ship()
#
# physical_prod = PhysicalProduct()
# digital_prod = DigitalProduct()
#
# ship_product(physical_prod)  # working
# ship_product(digital_prod)  # Exception: Digital products cannot be shipped!

# ========================== good eg =========================================
# from abc import ABC, abstractmethod
# class Shippable(ABC):
#     @abstractmethod
#     def ship(self):
#         pass
#
# class Downloadable(ABC):
#     @abstractmethod
#     def download(self):
#         pass
#
# class PhysicalProduct(Shippable):
#     def ship(self):
#         print("shipping physical product.")
#
# class DigitalProduct(Downloadable):
#     def download(self):
#         print("downloading digital product.")
#
# physical_item = PhysicalProduct()
# digital_item = DigitalProduct()
#
# print(physical_item.ship())
# print(digital_item.download())
# ================================== end ===============================================

# 5️⃣ D - Dependency Inversion Principle (DIP)
# ✅ High-level modules should not depend on low-level modules. Both should depend on abstractions.
# High-level module => It define the business logic (OrderProcessor)
# Low-level module => It handles specific details (EmailService, SMSService)

# good eg : In this approch if we need whatsapp notification service then we can add easily.
# extendable, scalable , maintainable and improved testability.

# bad eg :
# If we need SMS notifications, we need to change OrderProcessor which is not recommended.
# Difficult to switch or extend notification methods.
# class EmailService:
#     def send_email(self, message):
#         print(f"📧 Sending Email: {message}")
#
# class OrderProcessor:
#     def __init__(self):
#         self.email_service = EmailService()  # 🚨 Tightly coupled to EmailService
#     def process_order(self):
#          self.email_service.send_email("✅ Order confirmation sent!")  # 🚨 Hardcoded dependency
#
# order_processor = OrderProcessor()
# order_processor.process_order()
#
# # =============================== good eg ==========================================================
#
# from abc import ABC, abstractmethod
# class NotificationService(ABC):
#     @abstractmethod
#     def send(self, message):
#         pass
#
# # Step 2: Implement Different Notification Services
# class EmailService(NotificationService): # Depends on abstraction (NotificationService)
#     def send(self, message):
#         print(f"📧 Sending Email: {message}")
#
# class SMSService(NotificationService): # # Depends on abstraction (NotificationService)
#     def send(self, message):
#         print(f"📩 Sending SMS: {message}")
#
# class OrderProcessor:  # Depends on abstraction (NotificationService) through constructor
#     def __init__(self, notification_service: NotificationService):
#         self.notification_service = notification_service  # ✅ Injected Dependency
#
#     def process_order(self):
#         return self.notification_service.send("✅ Order confirmation sent!")  # ✅ Works for any notification service
#
#
#
# email_processor = OrderProcessor(EmailService())
# sms_processor = OrderProcessor(SMSService())
#
# email_processor.process_order()   # ✅ Works with Email
# sms_processor.process_order()     # ✅ Works with SMS
#

# NOte : SOLID : SO -> no abstraction required
#         LID : abstraction required.

# ================================== OTHER PRINCIPLES ==============================================

# 1. DRY : Don't Repeat Yourself:
# ===============================
# It means avoid duplicated code or redundancy. Reuse code as much as if possible.

# 2. KISS : Keep It Simple, Stupid:
# =================================
# It means that write simple, easy-to-understand code.

# 3. YAGNI : You Aren’t Gonna Need It:
# ===================================
# It means that don’t implement unused features or unneccessary code.

# 4. TDD : Test-Driven Development :
# ==================================
#
# it's a software development approach where tests are written before the actual code.
# Having 3 step:
# 1.Red: 	Write a test that fails because of functionality not yet implemented.
# 2.Green : Write the minimal code to pass the test.
# 2.Refactor: Improve the code without changing its behavior (tests ensure it's safe)

# ========================================== Some Imp Design patteren ============================================
# 1. Singleton : Creational type:
# ==============================
# It ensure that class has only one instance.
# eg : Logger, Configuration, DB connection

# eg:logger
# In an application, you may want to log messages to a file or console.
# But if we create a new logger object every time, it can:
# 1.Cause file access conflicts.
# 2.Break consistency.

# Solution: Use the Singleton Pattern to ensure only one Logger instance is used across the application.

# class Logger:
#     _instance = None
#
#     def __new__(cls): # python inbuilt special method which is calling before instance created so first keyword is cls here without classmethod.
#         if not cls._instance:
#             cls._instance = super().__new__(cls) #here calling inbuilt new method to create instanace.
#
#             cls._instance.log_file = open("app.log",
#                                           "a")  # log file shared by all we are appending file so that file not get overwrite.
#         return cls._instance  # here we are adding attribute .log_file to the new instance
#
#     def log(self, message):
#         self._instance.log_file.write(message + "\n")
#         self._instance.log_file.flush()  # file stored immediatly beficial for program crashes.
#
# logger1 = Logger()
# logger2 = Logger()
#
# logger1.log("App started")
# logger2.log("User logged in")
#
# print(logger1 is logger2)  # True → Both refer to the same instance

# 2. Factory : Creational type:
# =============================
# Create objects based on input.
# without specifying the exact class of the object that will be created.
# eg: Notification : At runtime we can choose notification type Using the Factory Pattern.

# Step 1: Define the interface (or base class) : partially implement class (interface)

# from abc import ABC,abstractmethod
# class Notification(ABC):
#     @abstractmethod
#     def send_notification(self, message):
#         pass


# class EmailNotification(Notification):   #Step 2:  Concrete classes : complete class
#     def send_notification(self, message):
#         print(f"Sending Email: {message}")
#
# class SMSNotification(Notification):
#     def send_notification(self, message):
#         print(f"Sending SMS: {message}")
#
# class WhatsappNotification(Notification):
#     def send_notification(self, message):
#         print(f"Sending whatsapp Notification: {message}")

# from enum import Enum
# class NotificationEnum(Enum):
#     EMAIL = "email"
#     SMS = "sms"
#     WHATSAPP = "whatsapp"

# class NotificationFactory:    # # Step 3: Factory Class
#     @staticmethod
#     def create_notification(notification_type):
#         notification_mapper = {
#             NotificationEnum.EMAIL.name: EmailNotification(),
#             NotificationEnum.SMS.name: SMSNotification(),
#             NotificationEnum.WHATSAPP.name: WhatsappNotification}
#         if notification_mapper.get(notification_type):
#             return notification_mapper.get(notification_type)
#         else:
#             raise ValueError("Unknown notification type")
#
# notification_type = input("Enter notification type (email/sms/push): ").lower()
# notification_type = NotificationEnum(notification_type)
# notification = NotificationFactory.create_notification(notification_type.name)
# notification.send_notification("Hello! This is a factory pattern demo.")


# 3. Observer : Behavioral type:
# ==============================
# Notify observers on state change. eg : UI events, Notifications
# If any state changes in main subject then all observers should automatically get notified about the state changes.

# eg : 1. youtube channel : when channel (main subject) upload new-video (state changes) then all subscriber (observers) got notification.
# eg : 2. chatbot or any messaging system.

# eg 3 : stockMarket : When the price changes in stock market then all observers should
# automatically get notified and take action.

# Subject : StockMarket
# Observers:  MobileTraderApp, NewsChannel,
# TradingBot (trading software where we can automatically buy and sell stock)

# Subject
class StockMarket:
    def __init__(self):
        self.observers = []  # here we are storing all objects of all observers
        self.price = {}  # here we are storing stock_name with respective its value (key-value pair)

    def register(self, observer):
        self.observers.append(observer)

    def unregister(self, observer):
        self.observers.remove(observer)

    def notify(self, stock_name):
        for observer in self.observers:
            # here observer is obj by using this obj we are calling update method which has define in app,bot,news.
            observer.update(stock_name, self.price[stock_name])

    def set_price(self, stock_name, price):
        self.price[stock_name] = price
        self.notify(stock_name)


# Observer Interface
class StockObserver:
    def update(self, stock_name, price):
        pass


# Concrete Observers
class MobileTraderApp(StockObserver):
    def update(self, stock_name, price):
        print(f"Mobile App: {stock_name} price updated to ₹{price}")


class TradingBot(StockObserver):
    def update(self, stock_name, price):
        if price < 500:
            print(f"TradingBot: Buying {stock_name} at ₹{price}")
        else:
            print(f"TradingBot: Watching {stock_name}, price ₹{price}")


class NewsChannel(StockObserver):
    def update(self, stock_name, price):
        print(f"News Update: {stock_name} hits ₹{price} on live market!")


market = StockMarket()  # subject

app = MobileTraderApp()  # observer
bot = TradingBot()  # observer
news = NewsChannel()  # observer

market.register(app)  # need to register all observer
market.register(bot)
market.register(news)

# Stock price changes
market.set_price("TCS", 490)
market.set_price("INFY", 610)

# 4. Strategy : Behavioral type: you can give open/closed principle eg.
# ==========================

# Section 2 — Exception Handling 
# Task 1 : -
"""
Q4. Create class AgeVerification: (4 Marks)
• Method set_age(age):
fi If age < 0 : raise ValueError
fi If age < 18 : raise custom UnderAgeError
fi If age > 100 : raise custom InvalidAgeError
fi Else : print 'Valid age!'
• Handle all exceptions with finally block
"""
class UnderAgeError(Exception):
    pass
class InvalidAgeError(Exception):
    pass
class AgeVerification:
    def set_age(self, age):
        try:
            if age < 0:
                raise ValueError("Age cannot be negative")
            elif age < 18:
                raise UnderAgeError("Underage: Age must be at least 18")
            elif age > 100:
                raise InvalidAgeError("Invalid age: Age cannot be greater than 100")
            else:
                print("Valid age!")
        except ValueError as ve:
            print(ve)
        except UnderAgeError as uae:
            print(uae)
        except InvalidAgeError as iae:
            print(iae)
        finally:
            print("Age verification completed.")
age_verification = AgeVerification()
age_verification.set_age(-5)  # Invalid age
age_verification.set_age(15)  # Underage
age_verification.set_age(150) # Invalid age
age_verification.set_age(25)  # Valid age

# Task 2 : -
"""
Q5. Create a Login System: (4 Marks)
• Private variable __password = 'python@123'
• Private variable __attempts = 3
• Method login(password):
fi Wrong password: attempts -= 1, show remaining
fi If attempts == 0: raise AccountLockedError
fi Correct: print 'Login successful!'
• Handle AccountLockedError with finally block.
"""

class AccountLockedError(Exception):
    pass
class LoginSystem:
    def __init__(self):
        self.__password = 'python@123'
        self.__attempts = 3
    def login(self, password):
        try:
            if password != self.__password:
                self.__attempts -= 1
                print(f"Wrong password. Remaining attempts: {self.__attempts}")
                if self.__attempts == 0:
                    raise AccountLockedError("Account locked due to too many failed attempts.")
            else:
                print("Login successful!")
        except AccountLockedError as ale:
            print(ale)
        finally:
            print("Login attempt completed.")
login_system = LoginSystem()
login_system.login("wrongpass")  # Wrong password
login_system.login("wrongpass")  # Wrong password
login_system.login("wrongpass")  # Wrong password, account locked
login_system.login("python@123")  # Correct password, but account is locked


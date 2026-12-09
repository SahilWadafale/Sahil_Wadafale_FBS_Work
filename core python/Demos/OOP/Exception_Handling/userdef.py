class Ageerror(Exception):
    def __init__(self, age):
        self.age = age
        # super().__init__(f"Invalid age: {age}")
    def __str__(self):
        return f"Invalid age: {self.age}."
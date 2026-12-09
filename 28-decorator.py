class Animal:
    def __init__(self, name):
        self.name = name

    @property #@decorator
    def show(self):
        print(f"Hello {self.name}")

obj = Animal("Lion")

obj.show



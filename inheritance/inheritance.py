class animal:
    def speak(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        return f"{self.name} is eating."

    def sleep(self):
        return f"{self.name} is sleeping."

class dog(animal):
    def bark(self):
        return f"{self.name} says Woof!"

class cat(animal):
    def meow(self):
        return f"{self.name} says Meow!"            
    
dog = dog()
dog.speak("Buddy")
print(dog.eat())    
print(dog.bark())
cat = cat()
cat.speak("Whiskers")
print(cat.meow())
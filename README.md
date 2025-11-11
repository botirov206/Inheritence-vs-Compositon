# Inheritance vs. Composition in Python

This project demonstrates two fundamental concepts in object-oriented programming: **Inheritance** and **Composition**. Both are ways to establish relationships between classes, but they do so in different ways.

## The Core Idea: "Is-A" vs. "Has-A"

A simple way to think about the difference is:

-   **Inheritance ("Is-A"):** You use this when a new class is a more specific *type* of an existing class. For example, a `Car` **is a** `Vehicle`. The new class gets all the attributes and methods of the parent automatically.

-   **Composition ("Has-A"):** You use this when a new class is *composed* of other classes. For example, a `Car` **has a** `Wheel` and an `Engine`. The `Car` class holds instances of the `Wheel` and `Engine` classes to do its work.

---

## 1. Inheritance

Inheritance creates a parent-child relationship. The child class inherits all the functionality of the parent and can add its own or override the parent's behavior.

**See the code:** `Inheritence.py`

### Example from our code:

In our example, a `manager` **is a** `user`, and an `admin` **is a** `manager`. This creates a direct, hierarchical chain.

```python
// From Inheritence.py

class user:
    def __init__(self, name):
        self.name = name
    
    def get_info(self):
        return f"{self.__class__.__name__.capitalize()}: {self.name}"
    
class manager(user): # manager is a user
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department
```

### When to use it?

-   When there is a clear hierarchical relationship.
-   When you want to share common code between closely related classes.

### Downsides:

-   **Rigid:** The relationship is fixed. A `manager` will *always* be a `user`.
-   **Fragile:** Changes in the parent class can easily break the child classes.

---

## 2. Composition

Composition builds complex objects by "composing" them from other, smaller objects. Instead of inheriting features, a class holds instances of other classes.

**See the code:** `Composition.py`

### Example from our code:

In this example, a `Manager` object **has a** `User` object inside it. It doesn't inherit from `User`; it just uses it.

```python
// From Composition.py

class User:
    def __init__(self, name):
        self.name = name
    
    def get_info(self):
        return f"User: {self.name}"

class Manager:
    def __init__(self, name, department):
        self.user = User(name) # Manager has a User
        self.department = department
```

### When to use it?

-   When you want more flexibility. You can change the "parts" of an object at runtime.
-   When you want to build complex functionality by combining independent components. This is often considered a more robust and scalable approach.

### Downsides:

-   Can require a bit more code to wire up the "parts" to the main object.

## Conclusion

The general rule in modern programming is to **favor composition over inheritance**. It leads to more flexible, modular, and understandable code. Use inheritance only when the "is-a" relationship is undeniable and the hierarchy is stable.

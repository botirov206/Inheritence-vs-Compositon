# --- Inheritance Example ---

class user:
    def __init__(self, name):
        self.name = name
    
    def get_info(self):
        return f"{self.__class__.__name__.capitalize()}: {self.name}"
    
class manager(user):
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department
    
    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, Department: {self.department}"

class admin(manager):
    def __init__(self, name, department, level):
        super().__init__(name, department)
        self.level = level
    
    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, Admin Level: {self.level}"

class superadmin(admin):
    def __init__(self, name, department, level, permissions):
        super().__init__(name, department, level)
        self.permissions = permissions
    
    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, Permissions: {', '.join(self.permissions)}"


# The "Difficult" Inheritance Approach for Auditor
# To create an Auditor that is a User and has an admin level but is NOT a Manager,
# we can't inherit from 'admin' (since 'admin' is-a 'manager').
# We are forced to inherit from 'user' and duplicate the 'level' logic.

class auditor(user):
    def __init__(self, name, level):
        super().__init__(name)
        self.level = level  # Duplicated logic from admin
    
    def get_info(self):
        base_info = super().get_info()
        # Duplicated display logic from admin
        return f"{base_info}, Admin Level: {self.level}"


print("Inheritance Example:")
u = user("John Doe")
m = manager("Jane Smith", "Sales")
a = admin("Peter Jones", "IT", 5)
sa = superadmin("Sue Green", "Operations", 10, ["all", "sudo"])
au = auditor("Gary Newman", 7) # Our new role

print(u.get_info())
print(m.get_info())
print(a.get_info())
print(sa.get_info())
print(au.get_info())


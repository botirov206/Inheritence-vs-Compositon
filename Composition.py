
class User:
    def __init__(self, name):
        self.name = name
    
    def get_info(self):
        return f"User: {self.name}"

class Manager:
    def __init__(self, name, department):
        self.user = User(name)
        self.department = department
    
    def get_info(self):
        return f"Manager: {self.user.name}, Department: {self.department}"

class Admin:
    def __init__(self, name, department, level):
        self.manager = Manager(name, department)
        self.level = level
    
    def get_info(self):
        return f"Admin: {self.manager.user.name}, Department: {self.manager.department}, Admin Level: {self.level}"

class SuperAdmin:
    def __init__(self, name, department, level, permissions):
        self.admin = Admin(name, department, level)
        self.permissions = permissions
    
    def get_info(self):
        return f"SuperAdmin: {self.admin.manager.user.name}, Department: {self.admin.manager.department}, Admin Level: {self.admin.level}, Permissions: {', '.join(self.permissions)}"

# The "Easy" Composition Approach for Auditor
# An Auditor 'has a' User and 'has a' level. We don't need a Manager.
# We can simply compose the User object and add the level attribute directly.
class Auditor:
    def __init__(self, name, level):
        self.user = User(name)
        self.level = level
    
    def get_info(self):
        return f"Auditor: {self.user.name}, Admin Level: {self.level}"


print("\nComposition Example:")
u_comp = User("John Doe")
m_comp = Manager("Jane Smith", "Sales")
a_comp = Admin("Peter Jones", "IT", 5)
sa_comp = SuperAdmin("Sue Green", "Operations", 10, ["all", "sudo"])
au_comp = Auditor("Gary Newman", 7) # Our new role

print(u_comp.get_info())
print(m_comp.get_info())
print(a_comp.get_info())
print(sa_comp.get_info())
print(au_comp.get_info())


class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.

    '''
    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None):

        if self.root is None:
            print("Tree is empty, please add a team lead.")
            return

        if current_node is None:
            current_node = self.root

        if current_node.name == manager_name:
            if side == "left" and current_node.left is None:
                current_node.left = EmployeeNode(employee_name)
                print(f"{employee_name} added as LEFT subordinate of {manager_name}.")
                return True

            elif side == "right" and current_node.right is None:
                current_node.right = EmployeeNode(employee_name)
                print(f"{employee_name} added as RIGHT subordinate of {manager_name}.")
                return True

            else:
                print(f"{manager_name} already has a {side} subordinate.")
                return False

        found_left = False
        found_right = False

        if current_node.left:
            found_left = self.insert(manager_name, employee_name, side, current_node.left)

        if current_node.right:
            found_right = self.insert(manager_name, employee_name, side, current_node.right)    

        if not (found_left or found_right):
            if current_node == self.root:
                print(f"Manager {manager_name} not found in the tree.")
            return False
        return True
    
    def print_tree(self, node=None, level=0):
        if node is None:
            if level == 0:
                node = self.root

            if node is None:
                print("The team structure is empty.")
                return
            else:
                return

        indent = "    " * level
        print(f"{indent}- {node.name}")

        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)   

# Test your code here
tree = TeamTree()
tree.root = EmployeeNode("Jordan")

tree.insert("Jordan", "Alex", "left")
tree.insert("Jordan", "Taylor", "right")
tree.insert("Riley", "Morgan", "left")
tree.insert("Riley", "Dana", "right")
tree.insert("Alex", "Sam", "left")
tree.insert("Jordan", "Jamie", "right")

tree.print_tree()

# CLI functionality
def company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ")
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            side = side.lower()
            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break
        else:
            print("❌ Invalid option. Try again.")
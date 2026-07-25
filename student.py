class Student:

    def __init__(self, name, roll, age, branch, marks):
        self.name = name
        self.roll = roll
        self.age = age
        self.branch = branch
        self.marks = marks

    def display(self):
        print("Name   :", self.name)
        print("Roll   :", self.roll)
        print("Age    :", self.age)
        print("Branch :", self.branch)
        print("Marks  :", self.marks)
        print("--------------------")

    def to_dict(self):
        return {
        "name" : self.name,
        "roll" : self.roll,
        "age" : self.age,
        "branch" : self.branch,
        "marks" : self.marks,
    }    


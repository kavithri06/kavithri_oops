class student:
    def __init__(self, name, Reg_no, department, address, phonenumber, year):
        self.name = name
        self.Reg_no = Reg_no
        self.department = department
        self.address = address
        self.phonenumber = phonenumber
        self.year = year

    def display(self):
        print("Name:", self.name)
        print("Reg No:", self.Reg_no)
        print("Department:", self.department)
        print("Address:", self.address)
        print("Phone Number:", self.phonenumber)
        print("Year:", self.year)


s1 = student("Kavithri", "12345", "Biomedical", "Chennai", "9876543210", "3rd Year")
 
s1.display()
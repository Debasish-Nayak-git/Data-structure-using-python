class operator:
    def __init__(self, a, b):
        self.a=a
        self.b=b
    def arithmatic_operate(self,operator_type):
        self.operator_type=operator_type
        if self.operator_type=="+":
            return self.a+self.b
        elif self.operator_type=="-":
            return self.a-self.b
        elif self.operator_type=="*":
            return self.a*self.b
        elif self.operator_type=="/":
            if self.b==0:
                return "Division by zero error"
            return self.a/self.b
        elif self.operator_type=="//":
            if self.b==0:
                return "Division by zero error"
            return self.a//self.b
        elif self.operator_type=="**":
            return self.a**self.b
        else:
            return "Invalid operator type"
    def Relational_operate(self,operator_type):
        self.operator_type=operator_type
        if self.operator_type=="<":
            return self.a<self.b
        elif self.operator_type==">":
            return self.a>self.b
        elif self.operator_type=="==":
            return self.a==self.b
        elif self.operator_type=="!=":
            return self.a!=self.b
        elif self.operator_type=="<=":
            return self.a<=self.b
        elif self.operator_type==">=":
            return self.a>=self.b
        else:
            return "Invalid operator type"        
    def logical_operate(self,operator_type):
        self.operator_type=operator_type
        if self.operator_type=="and":
            return self.a and self.b
        elif self.operator_type=="or":
            return self.a or self.b
        elif self.operator_type=="not":
            return not self.a
        else:
            return "Invalid operator type"        
    def bitwise_operate(self,operator_type):
        self.operator_type=operator_type
        if self.operator_type==">>":
            return self.a>>self.b
        elif self.operator_type=="<<":
            return self.a<<self.b
        elif self.operator_type=="&":
            return self.a&self.b
        elif self.operator_type=="|":
            return self.a|self.b
        elif self.operator_type=="^":
            return self.a^self.b
        elif self.operator_type=="~":
            return ~self.a 
        else:
            return "Invalid operator type"


while True:
    print("Select operation:")
    print("1. Arithmatic")
    print("2. Relational")
    print("3. Logical")
    print("4. Bitwise")
    print("5. Exit")
    choice = input("Enter choice(1/2/3/4/5): ")
    if choice=="5":
        break
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    op = operator(a,b)
    if choice=="1":
        operator_type=input("Enter operator type (+,-,*,/,//,**): ")
        print(op.arithmatic_operate(operator_type))
    elif choice=="2":
        operator_type=input("Enter operator type (<,>,==,!=,<=,>=): ")
        print(op.Relational_operate(operator_type))
    elif choice=="3":
        operator_type=input("Enter operator type (and,or,not): ")
        print(op.logical_operate(operator_type))
    elif choice=="4":
        operator_type=input("Enter operator type (>>,<<,&,|,^,~): ")
        print(op.bitwise_operate(operator_type))
    else:
        print("Invalid input")
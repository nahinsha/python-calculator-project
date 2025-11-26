class Calculator:
  def __init__(self):
      pass
  def add(self,a,b):
    return f"{a} + {b} = {a+b}"
  
  def subtract(self,a,b):
    return f"{a} - {b} = {a-b}" 
  
  def multiply (self,a,b):
    return f"{a} * {b} = {a*b}"
  
  def divide (self,a,b):
    if b==0:
      raise ZeroDivisionError("Cannot divide by zero")
    return f"{a} / {b} = {a/b}"
  
  def show_all_operations(self, a, b):
    print("The addition result is:", self.add(a, b))
    print("The subtraction result is:", self.subtract(a, b))
    print("The multiplication result is:", self.multiply(a, b))
    
    try:
        print("The division result is:", self.divide(a, b))
    except ZeroDivisionError:
        print("The division result is: Cannot divide by zero")

  def show_menu(self):
    print("\n---Display the menu--") 
    print("1. Add")
    print("2. Subtract")
    print("3. multiply")
    print("4. Divide")
    print("5. show_all_operations")
    print("6. Exit \n")
  #Input Validation
  def input_number(self,n):
    while True:
      try:
        value=float(input(n))
        return value
      except ValueError:
              print("Invalid input! Please enter a valid number.")
  def run(self):
    try:
      while True:
        self.show_menu()
        try:

            #Menu input check
            menu_input = input("Enter your choice from 1-6: ")#1st e  string hisebe input nicchi
            if not menu_input.isdigit():#check korchi input ta ki number naki string
                print("Numbers only! Try again.")
                continue
            
            choice = int(menu_input)#number take int banacchi

            if choice < 1 or choice > 6:#check korchi input ki menu number er baire naki
                print("Please enter a valid option (1-6)")
                continue
            
            if choice==6:
              print("Exiting the calculator, Goodbye")
              break  
            
            a=self.input_number("enter the first number: ")
            b=self.input_number("enter the second number: ")
        
            if choice==1:
              print(self.add(a,b))
            elif choice==2:
              print(self.subtract(a,b))
            elif choice==3:
              print(self.multiply(a,b)) 
            elif choice==4:
              print(self.divide(a,b))
            elif choice==5:
              self.show_all_operations(a,b)
            else:
              print("invalid Choice! please share the valid input")  
        except ValueError:
          print("invalid input")
        except ZeroDivisionError as e:
          print(f"Error: {e}")  
        except Exception as e:
          print(f"Unexpected error: {e}")
    finally:
      print("thank you for using the Calculator")              
    


cal=Calculator()
cal.run()
    
    
                                     
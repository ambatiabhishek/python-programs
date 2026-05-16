'''try:
    a=78
    b=0
    c=a/b
except ZeroDivisionError:
        print("dividing by zero")
else:
    print(c)
finally:
    print("program completed")'''





'''#Value Error
try:
    a=int("10")
except ValueError:
    print("give numbers only")
else:
    print(a)
finally:
    print("program completed")'''




'''#Type Error
try:
    a=12+"10"
except TypeError:
    print("give numbers only")
else:
    print(a)
finally:
    print("program completed")'''




'''try:
    l=[90,"ten",40]
    a=l[0]+int(l[1])   
except  (ValueError,TypeError) as e:
    print("Error",e)
else:    
    print(a)
finally:
    print("program completed")'''




'''class InvalidAgeError(Exception):
    def __init__(self,age,msg="Age should be>0 and <=150"):
        self.age=age
        self.msg=msg
        super().__init__(self.msg)
def set_age(age):
    if(age<0 or age>150):
        raise InvalidAgeError(age)
    else:
        print(age)
try:
    set_age(160)
except InvalidAgeError as e:
    print(e)'''





        
'''class InvalidAgeError(Exception):
    def __init__(self,age,msg="Age should be>18 and <=80"):
        self.age=age
        self.msg=msg
        super().__init__(self.msg)
def set_age(age):
    if(age<18 or age>80):
        raise InvalidAgeError(age)
    else:
        print("eligible to vote")
try:
    set_age(19)
except InvalidAgeError as e:
    print("not eligible") '''







'''class Product:
    def _init_(self,name,base_price,stock):
        self.name=name
        self.base_price=base_price
        self.stock=stock
    def get_price(self):
        if self.stock<10:
            return self.base_price*1.2
        elif self.stock<=50:
            return self.base_price
        else:
            return self.base_price*0.9
    def update_stock(self,quantity):
            if self.stock+quantity<0:
                print("Not enough stock available!")
            else:
                self.stock+=quantity
                print(f"stock updated.Current stock:{self.stock}")
    def display(self):
        print(f"Product:{self.name}")
        print(f"stock:{self.stock}")
        print(f"current price:{self.get_price():2f}")
        print("-"*30)
p1=Product("pen",100,20)
p1.display()
p1.update_stock(-15)
p1.display()
p1.update_stock(40)
p1.display()'''







'''class converter:
   def inches_to_feet(self,inches):
        return inches/12
   def feet_to-inches(self,feet):
        return feet*12
    def cm_to_meters(self,cm):
        return cm/100
    def maters_to_cm(self,meters):
        return meters*100    
    def kg_to_grams(self,kg):
        return kg*1000    
    def grams_to_kg(self,grams):
        return grams/1000

















          

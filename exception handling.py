
#1
try:
    n=input("Enter: ").split()
    print(int(n[0])/int(n[1]))
except ValueError:
    print("value error")
except ZeroDivisionError:
    print("Zero Division Error")

#2
try:
    l=[10,20,30,40,50]
    n=input("Enter index and divisior ").split()
    print(l[int(n[0])]/int(n[1]))
except ValueError:
    print("value error")
except ZeroDivisionError:
    print("Zero Division Error")
except IndexError:
     print("Out_of_Range")

#3
try:
    n=input("Enter: ").split()
    if int(n[0]>n[1]):
        raise ValueError
    else:
        print("Success")
except ValueError:
    print("value error")
    
#4
n=int(input("Enter a age :"))
assert n<=0 and n>=120,"Ivalid age"

#5
try:
    n=input("Enter: ").split()
    assert len(n)<1,"Out of range"
    print((int(n[0])*(9/5))+32)
except ValueError:
    print("value error")
else:
    print("Success")
finally:
    print("Excuetion over")

#6
try:
    d={"alice": 90, "bob": 85, "charlie": "N/A"}
    n=input("Enter name ")
    d[n]+=5
except Exception:
    print("error")

#7
class DatabaseConnection:
    def connect(self):
        pass
    def execute(self, query):
        if "DROP" in query.upper():
            raise PermissionError("Permission Denied")
        print("Query Executed")
    def close(self):
        print("Connection Closed")
query = input().strip()
db = DatabaseConnection()
try:
    db.connect()
    db.execute(query)
except PermissionError as e:
    print(f"Error: {e}")
finally:
    db.close()

#8
class weakPasswordError(Exception):
    pass    
try:
    n=input("Enter password :")
    if len(n)>=8:
        if all(u.isupper() for u in n):
            if all(u.isdigit() for u in n):
                print("Strong Password")
            else:
                 raise weakPasswordError("No digit")
        else:
             raise weakPasswordError("No uppercase")
    else:
        raise weakPasswordError("Too small")
except weakPasswordError as e:
    print(f"Error: {e}")

#9
import math
class MathDomainError(Exception):
    pass
items = input().split()
try:
    for item in items:
        try:
            num = float(item)
            root = math.sqrt(num)
            print(root)
        except ValueError:
            raise MathDomainError("Negative value encounter")
except MathDomainError as e:
    print(f"Domain Error: {e}")

#10
try:
    n=input("Enter").split()
    assert int(n[1])>0 and int(n[2])>0 ,"Not valid quantity or price"
    assert int(n[3])>0 and int(n[3])<=100,"Not valid Discount"
    b=((int(n[1])*int(n[2])))*(1-(int(n[3])/100))
except AssertionError as e:
    print(f"Error {e}")
except:
    print("Unknown Error")
else:
    print(f"Total for {n[0]} {b}")
finally:
    print("log succesfully")

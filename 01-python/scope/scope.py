def f1():
    x=88
    def f2():
        print(x)
    return f2
myRes = f1()
myRes()    

def chaiCode(num):
    def actual(x):
        return x ** num
    return actual
f = chaiCode(2)
g = chaiCode(3)

print(f(3))
print(g(3))
 
 
x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(x)  # Python finds 'local' first and prints: local
        
    inner()

outer()

def make_multiplier(factor):
    # 'factor' lives in the Enclosing scope
    def multiply(number):
        # 'multiply' is a closure that remembers 'factor'
        return number * factor
        
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # Output: 10 (remembers factor = 2)
print(triple(5))  # Output: 15 (remembers factor = 3)

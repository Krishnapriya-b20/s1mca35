class Rectangle:
    def __init__(self,length,width):
        self.__length=length
        self.__width=width
    def area(self):
        return self.__length*self.__width
    def __lt__(self,other):
        return self.area()<other.area()
l1=int(input("\nEnter length of first rectangle:"))
w1=int(input("\nEnter width of first rectangle:"))
l2=int(input("\nEnter length of second rectangle:"))
w2=int(input("\nEnter width of second rectangle:"))
r1=Rectangle(l1,w1)
r2=Rectangle(l2,w2)
if r1<r2:
    print("\nSecond rectangle has greater area")
elif r2<r1:
    print("\nFirst rectangle has greater area")
else:
    print("\nBoth rectangle has equal area")

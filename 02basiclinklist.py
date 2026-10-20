class Node:

    def __init__(self,value):
        self.data=value
        self.next=None
a=Node(13) 
b=Node(20)
c=Node(11)
a.next=b
print(a)       
print(a.data)
print(a.next)
print(b)
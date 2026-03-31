class Stack:
    def __init__(self):
        self.qlist=[]

    def isEmpty(self):
        return len(self.qlist) == 0

    def push(self,item):
        return self.qlist.append(item)


    def pop(self):
        if self.isEmpty():
            return "stack is empty" 
        
        return self.qlist.pop()


    def display(self):
        if self.isEmpty():
            print("Stsck is empty")
        else:
            for x in reversed(self.qlist):
                print(x)

    def __len__(self):
        if self.isEmpty():
            print("Stsck is empty") 
        return len(self.qlist) 
    def peek(self):
        if self.isEmpty():
            return "stack is empty" 
        return self.qlist[-1]    
        

def main():
    list=Stack()
    ls=[10,20,30,40,50,60] 
    # ls=[]
    for x in ls:
        list.push(x)
    x =list.pop()
    print("Poped elemnt is:",x)
    print("The top elemnt of stack is:",list.peek())    
    list.display()
    print("Len of the stack is :",list.__len__())
main()    
    


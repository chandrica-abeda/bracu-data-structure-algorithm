# -*- coding: utf-8 -*-
"""
Created on Sun Mar 21 01:44:26 2021

@author: Chandrica
"""


# Task_1


class Node:
    def __init__(self, e, n):
        self.element = e
        self.next = n

# Task_2


class MyList:
    def __init__(self, a=None):
        self.head = None
        next = None
        
        if a == None:
            self.head = None
        
        elif isinstance(a, list):
            self.head = None
            tail = None

            for i in a:
                n = Node(i, None)
                if self.head is None:
                    self.head = n
                    tail = n
                else:
                    tail.next = n
                    tail = n

        elif isinstance(a, MyList):
            self.head = None
            tail = None
            a.head = temp

            while temp != None:
                n = Node(temp.element, None)

                if self.head is None:
                    self.head = n
                    tail = n
                else:
                    tail.next = n
                    tail = n
                    
                temp = temp.next

        else:
            print("Wrong datatype passed in the constructor so creating an empty MyList")
            self.head = None
            next = None

    
    def showList(self):
        n = self.head
        while n is not None:
            print(n.element, end=' ')
            n = n.next
        print()

    
    def isEmpty(self):
        return self.head == None

    
    def clear(self):
        self.head = None
        return self

    
    def insert(self, newElement):
        if self.head is None:
            self.head = Node(newElement, None)
            return self
        
        n = self.head
        while n.next is not None:
            if n.element == newElement:
                print("Same Element")
                return self
            n = n.next
        n.next = Node(newElement, None)
        return self

    
    def insertNew(self, newElement, index):
        if index < 0:
            raise IndexError
        idx = 0
        if index == 0:
            self.head = Node(newElement, self.head)
            return self

        n = self.head
        prev = None
        while n is not None:
            if n.element == newElement:
                print("Same element")
                break
            if idx == index:
                prev.next = Node(newElement, n)
                break
            prev = n
            n = n.next
            idx += 1
        else:
            if index == idx:
                prev.next = Node(newElement, n)
            else:
                raise IndexError
        return self

    
    def remove(self, deleteKey):
        h = self.head
        prev = None
        while h != None:
            if h.element == deleteKey:
                if prev is None:
                    if h.next is None:
                        self.head = None
                    else:
                        self.head = h.next
                    break
                prev.next = h.next
                break
            prev = h
            h = h.next
        return self

            
# Task_3


    def evenNumbers(self):
        rv = MyList()
        
        n = self.head
        if n is None:
            return rv

        while n is not None:
            if n.element % 2 == 0:
                rv.insert(n.element)
            n = n.next

        return rv

    
    def checkElement(self, checkElem):
        n = self.head
        while n is not None:
            if n.element == checkElem:
                return True
            n = n.next
        return False

    
    def reverseList(self):
        if self.head is None:
          return self

        if self.head.next is None:
            return MyList([self.head.element])

        head = self.head
        self.head = self.head.next

        rv = self.reverseList()
        rv.insert(head.element)
        
        self.head = head
        
        return rv


    def sortList(self):
        if self.head is None or self.head.next is None:
            return self
        prev = self.head
        n = self.head.next
        while n is not None:
            if prev.element > n.element:
                temp = prev.element
                prev.element = n.element
                n.element = temp
            else:
                n = n.next

        head = self.head
        self.head = self.head.next
        self.sortList()
        self.head = head
        return self


    def sumList(self):
        n = self.head
        listSum = 0
        while n is not None:
            listSum = listSum + n.element
            n = n.next
        return listSum

        
    def rotateList(self, direc, k):
        i = 0
        while i < k:
            if direc == "left":
                head = self.head.element
                self.remove(head)
                self.insert(head)
            else:
                if self.head is None or self.head.next is None:
                    return
                n = self.head
                while n.next is not None:
                    n = n.next
                self.remove(n.element)
                self.insertNew(n.element, 0)
            i += 1
        return self


if __name__ == "__main__":
    
    l = MyList([1, 2, 3, 4, 5])
    
    l.showList()
    print(l.isEmpty())
    l.insert(6).showList()
    l.insertNew(9, 2).showList()
    l.remove(9).showList()
    

    l.evenNumbers().showList()
    
    print(l.checkElement(1))
    print(l.checkElement(3))
    print(l.checkElement(6))
    print(l.checkElement(9))

    print("Actual:", end=" ")
    l.showList()
    
    print("Revese:", end=" ")
    l.reverseList().showList()
    
    print("Sort:", end=" ")
    l.sortList().showList()
    
    print("Sum:", end=" ")
    l.sumList()

    print("Left(2):", end=" ")
    l.rotateList("left", 2).showList()
    
    print("Left(2) then Sort:", end=" ")
    l.rotateList("left", 2).sortList().showList()
    
    print("Revese then Sort:", end=" ")
    l.rotateList("left", 2).sortList().showList()

    print("Right(2):", end=" ")
    l.rotateList("right", 2).showList()

    l.clear().showList()
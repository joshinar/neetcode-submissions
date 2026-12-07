class Node:
    def __init__(self, key):
        self.key=key
        self.next=None
class MyHashSet:


    def __init__(self):
        self.arr=[None]*10000
    def hashKey(self,key):
        return key%len(self.arr)


    def add(self, key: int) -> None:
        index = self.hashKey(key)
        node = self.arr[index]
        if not node:
            self.arr[index]=Node(key)
            return
        while node:
            if node.key==key:
                return
            if node.next == None:
                node.next = Node(key)
                return
            node=node.next


        

    def remove(self, key: int) -> None:
        index = self.hashKey(key)
        node = self.arr[index]        
        if node is None:
            return
        if node.key == key:
            self.arr[index] = node.next
            return
        pre=node
        while node:
            if node.key == key:
                pre.next=node.next
                return
            pre=node
            node=node.next
        return
        

    def contains(self, key: int) -> bool:
        index = self.hashKey(key)
        node = self.arr[index] 
        if node is None:
            return False
        while node:
            if node.key == key:
                return True
            node=node.next
        return False            
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
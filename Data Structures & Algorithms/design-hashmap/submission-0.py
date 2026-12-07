class Node:
    def __init__(self, key,val):
        self.key=key
        self.val=val
        self.next=None
class MyHashMap:

    def __init__(self):
        self.arr=[None]*1000

    def hashKey(self,key):
        return key%len(self.arr)

    def put(self, key: int, value: int) -> None:
        index = self.hashKey(key)
        node = self.arr[index]
        if not node:
            self.arr[index]=Node(key,value)
            return
        while node:
            if node.key==key:
                node.val=value
                return
            if node.next == None:
                node.next = Node(key,value)
                return
            node=node.next       

    def get(self, key: int) -> int:
        index = self.hashKey(key)
        node = self.arr[index] 
        if node is None:
            return -1
        while node:
            if node.key == key:
                return node.val
            node=node.next
        return -1     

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


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
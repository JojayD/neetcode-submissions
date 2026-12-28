class Node:
    def __init__(self,key,val):
        self.key=key
        self.val = val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap=capacity
        self.left,self.right = Node(0,0), Node(0,0)
        self.cache={}
        self.left.next, self.right.prev = self.right, self.left 

    def insert(self,node):
        #plan to insert from the right side, this means taking whatever we have on the right and setings its prev to it and whatever is currently pointing to the right we have to set it to the node itself
        prev, nxt = self.right.prev, self.right
        node.prev, node.next= prev, nxt
        prev.next = nxt.prev = node

    def remove(self,node):
        #removing a node we take whatever node currently is at and we basically disconnect the next node from it and its previous node from it 
        prev,nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val


    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = Node(key,value)
            self.insert(self.cache[key])
        else:
            new_node = Node(key,value)  
            self.remove(self.cache[key])
            self.cache[key] = new_node
            self.insert(new_node)
        
        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

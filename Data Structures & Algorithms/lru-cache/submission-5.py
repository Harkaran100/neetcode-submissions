class ListNode:
    def __init__(self,val,key,next,prev):
        self.val = val
        self.key = key
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashMap = {} # key -> link list ref(contains val)

        # dummyNodes
        self.left = ListNode(0,None,None,None)
        self.right = ListNode(0,None,None,self.left)
        self.left.next = self.right
        

    def get(self, key: int) -> int:
        # if doesnt exist
        if key not in self.hashMap:
            return -1
        self.remove(self.hashMap[key])
        self.add(self.hashMap[key])
        lNode = self.hashMap[key]
        return lNode.val

        

    def put(self, key: int, value: int) -> None:
        if key in self.hashMap: # simply update no need to check for eviction
            self.remove(self.hashMap[key])
            newNode = ListNode(value,key,None,None)
            self.add(newNode)
            self.hashMap[key] = newNode # update ref in hashMap
        else: # need to first check if eviction and then add
            if self.capacity == 0:
                rKey = self.left.next.key
                del self.hashMap[rKey]
                self.remove(self.left.next)
                self.capacity += 1
            self.capacity -= 1
            newNode = ListNode(value,key,None,None)
            self.add(newNode)
            if key not in self.hashMap:
                self.hashMap[key] = None
            self.hashMap[key] = newNode

            

    def remove(self,Node): # always from left ONLY
        Node.prev.next = Node.next
        Node.next.prev = Node.prev

    def add(self,Node):
        self.right.prev.next = Node
        Node.prev = self.right.prev

        self.right.prev = Node
        Node.next = self.right


        
# evict least recently used if at capacity and need to add new
# key is used if get or put ran on it

# thinking of using a hashmap regarding the key value pair

#use 2 pointer
# have dummys left and right, in between are the values
# need to keep track of capacity
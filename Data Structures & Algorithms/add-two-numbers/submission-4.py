# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0
        while l1 and l2:
            added = l1.val +l2.val + carry
            if added <= 9: # no carry
                newNode = ListNode(added) # how to attach next
                carry = 0
            else:
                carry = 1
                nonCarryVal = added % 10
                newNode = ListNode(nonCarryVal)

            curr.next = newNode
            curr = curr.next
            l1 = l1.next
            l2 = l2.next
        if carry == 0:
            if l1:
                curr.next = l1
            if l2:
                curr.next = l2
        if carry == 1:
            while l1:
                added = l1.val + carry
                if added <= 9:
                    newNode = ListNode(added)
                    curr.next = newNode
                    curr = curr.next
                    l1 = l1.next
                    curr.next = l1
                    carry = 0
                    break
                else:
                    nonCarryVal = added % 10
                    newNode = ListNode(nonCarryVal)
                    curr.next = newNode
                    curr = curr.next
                    l1 = l1.next

            while l2:
                added = l2.val + carry
                if added <= 9:
                    newNode = ListNode(added)
                    curr.next = newNode
                    curr = curr.next
                    l2 = l2.next
                    curr.next = l2
                    carry = 0
                    break
                else:
                    nonCarryVal = added % 10
                    newNode = ListNode(nonCarryVal)
                    curr.next = newNode
                    curr = curr.next
                    l2 = l2.next
            if carry == 1:
                newNode = ListNode(1)
                curr.next = newNode
                curr = curr.next
        

        
                
        return dummy.next

        
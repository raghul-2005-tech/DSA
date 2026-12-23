# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy=ListNode(0,head)
        leftprev,cur=dummy,head
        #we need to get the cur pointer points to left position and prev pointer points to the node before left position
        for i in range(left-1):
            leftprev,cur=cur,cur.next
        #now we need to reverse the sublist and put the next of the left position node to Null and how many times iterate is equal to right-left+1
        prev=None
        for i in range(right-left+1):
            temp=cur.next
            cur.next=prev
            prev,cur=cur,temp
        #at the last iteration prev is at our right position and cur is next to right pos
        leftprev.next.next=cur
        leftprev.next=prev
        
        return dummy.next







            

        
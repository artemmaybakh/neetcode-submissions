# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
    
        dummy = ListNode(0, head)
        group_prev = dummy

        
        while head:
            
            k_head = group_prev.next
            check_head = group_prev.next
            
            for _ in range(k):
                if check_head:
                    check_head = check_head.next
                else:
                    return dummy.next
            
            next_head = check_head
                    
            while head and head is not next_head:
                nexti = head.next 
                head.next = check_head 
                check_head = head 
                head = nexti
                
            group_prev.next = check_head
            group_prev = k_head
                
        return dummy.next
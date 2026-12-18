# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        current = None
        head = None

        n = len(lists)

        have_remaining_nodes = True

        heap = []

        for i in range(n):
            if lists[i]:
                heapq.heappush(heap, (lists[i].val, i, lists[i]))
        
        while heap:
            min_priority, list_index, node = heapq.heappop(heap)

            if head is None:
                head = node
                current = node
            else:
                current.next = node
                current = current.next
            
            if node.next:
                heapq.heappush(heap, (node.next.val, list_index, node.next))
        
        
        return head
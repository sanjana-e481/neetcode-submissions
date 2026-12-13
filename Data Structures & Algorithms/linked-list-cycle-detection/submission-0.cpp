/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    bool hasCycle(ListNode* head) {
        ListNode dummy(0);
        while(head){
            if(head->next == &dummy)
                return true;
            ListNode* prev = head;
            head = head->next;
            prev->next = &dummy;
        }
        return false;
    }
};

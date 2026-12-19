struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2) {
    struct ListNode *list = NULL;
    struct ListNode *tail = NULL;

    while (list1 != NULL && list2 != NULL) {
        struct ListNode *n = malloc(sizeof(struct ListNode));
        if (!n) {
            return NULL;
        }
        n->next = NULL;
        if (list1->val < list2->val) {
            n->val = list1->val;
            list1 = list1->next;
        } else {
            n->val = list2->val;
            list2 = list2->next;
        }
        if (list == NULL) {
            list = n;
            tail = n;
        } else {
            tail->next = n;
            tail = n;
        }
    }
    if (list1 != NULL) {
        if (tail != NULL) {
            tail->next = list1;
        } else {
            list = list1;
        }
    } else if (list2 != NULL) {
        if (tail != NULL) {
            tail->next = list2;
        } else {
            list = list2;
        }
    }
    return list;
}

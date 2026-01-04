class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __repr__(self):
        return str(self.data)


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def from_list(self, data_list):
        for item in data_list:
            self.append(item)

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __repr__(self):
        return " -> ".join(map(str, self.to_list())) + " -> None"


def reverse_linked_list(head):
    prev = None
    current = head
    
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    
    return prev


def merge_sort_linked_list(head):
    if head is None or head.next is None:
        return head
    
    middle = get_middle(head)
    next_to_middle = middle.next
    middle.next = None
    
    left = merge_sort_linked_list(head)
    right = merge_sort_linked_list(next_to_middle)
    sorted_list = merge_sorted_lists(left, right)
    
    return sorted_list


def get_middle(head):
    if head is None:
        return head
    
    slow = head
    fast = head
    
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow


def merge_sorted_lists(list1, list2):
    dummy = Node(0)
    tail = dummy
    
    while list1 and list2:
        if list1.data <= list2.data:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
    
    if list1:
        tail.next = list1
    elif list2:
        tail.next = list2
    
    return dummy.next


def reverse_linked_list_helper(linked_list):
    linked_list.head = reverse_linked_list(linked_list.head)
    return linked_list


def sort_linked_list_helper(linked_list):
    linked_list.head = merge_sort_linked_list(linked_list.head)
    return linked_list


def merge_linked_lists_helper(list1, list2):
    merged_head = merge_sorted_lists(list1.head, list2.head)
    result = LinkedList()
    result.head = merged_head
    return result


if __name__ == "__main__":
    ll1 = LinkedList()
    ll1.from_list([1, 2, 3, 4, 5])
    print(f"Original: {ll1}")
    reverse_linked_list_helper(ll1)
    print(f"Reversed: {ll1}")
    
    ll2 = LinkedList()
    ll2.from_list([64, 34, 25, 12, 22, 11, 90])
    print(f"Original: {ll2}")
    sort_linked_list_helper(ll2)
    print(f"Sorted: {ll2}")
    
    ll3 = LinkedList()
    ll3.from_list([1, 3, 5, 7, 9])
    ll4 = LinkedList()
    ll4.from_list([2, 4, 6, 8, 10])
    print(f"List 1: {ll3}")
    print(f"List 2: {ll4}")
    merged = merge_linked_lists_helper(ll3, ll4)
    print(f"Merged: {merged}")

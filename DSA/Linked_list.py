# Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Delete a node
    def delete_node(self, key):
        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            return

        while temp and temp.next:
            if temp.next.data == key:
                temp.next = temp.next.next
                return
            temp = temp.next

        print("Element not found!")

    # Search an element
    def search(self, key):
        temp = self.head

        while temp:
            if temp.data == key:
                print("Element found!")
                return
            temp = temp.next

        print("Element not found!")

    # Display linked list
    def display(self):
        temp = self.head

        if temp is None:
            print("Linked List is empty!")
            return

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main Program
ll = LinkedList()

ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)

print("Original Linked List:")
ll.display()

ll.insert_beginning(5)
print("After inserting at beginning:")
ll.display()

ll.delete_node(20)
print("After deleting 20:")
ll.display()

ll.search(30)




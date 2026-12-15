# Queue Implementation using List

queue = []

# Enqueue - Insert element
def enqueue():
    value = int(input("Enter element: "))
    queue.append(value)
    print(value, "inserted successfully")

# Dequeue - Remove element
def dequeue():
    if len(queue) == 0:
        print("Queue is empty!")
    else:
        print("Deleted element:", queue.pop(0))

# Peek - Display front element
def peek():
    if len(queue) == 0:
        print("Queue is empty!")
    else:
        print("Front element:", queue[0])

# Display Queue
def display():
    if len(queue) == 0:
        print("Queue is empty!")
    else:
        print("Queue:", queue)

# Main Menu
while True:
    print("\n--- QUEUE MENU ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        enqueue()
    elif choice == 2:
        dequeue()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Program Ended!")
        break
    else:
        print("Invalid choice!")
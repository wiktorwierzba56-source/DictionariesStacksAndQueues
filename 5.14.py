from collections import deque

def customer_service():
    queue = deque()  # Initialize an empty queue
    next_ticket = 1  # Start ticket numbering from 1

    while True:
        print("\nCustomer Service Menu:")
        print("1 - New customer arrives")
        print("2 - Serve next customer")
        print("3 - Show queue")
        print("4 - Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            # New customer
            queue.append(next_ticket)
            print(f"Customer added with ticket number: {next_ticket}")
            next_ticket += 1

        elif choice == "2":
            # Serve next customer
            if queue:
                served = queue.popleft()
                print(f"Serving customer with ticket number: {served}")
            else:
                print("No customers in the queue.")

        elif choice == "3":
            # Display the queue
            if queue:
                print("Current queue:", list(queue))
            else:
                print("The queue is empty.")

        elif choice == "4":
            print("Exiting customer service system.")
            break

        else:
            print("Invalid choice. Please try again.")


# Run the customer service program
customer_service()

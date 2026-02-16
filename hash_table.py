class Contact:
    '''
    Contact class to represent a contact with a name and number.
    Attributes:
        name (str): The name of the contact.
        number (str): The phone number of the contact.
    '''
    def __init__(self, name, number):
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number}"

class Node:
    '''
    Node class to represent a single entry in the hash table.
    Attributes:
        key (str): The key (name) of the contact.
        value (Contact): The value (Contact object) associated with the key.
        next (Node): Pointer to the next node in case of a collision.
    '''
   
   def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    '''
    HashTable class to represent a hash table for storing contacts.
    Attributes:
        size (int): The size of the hash table.
        data (list): The underlying array to store linked lists for collision handling.
    Methods:
        hash_function(key): Converts a string key into an array index.
        insert(key, value): Inserts a new contact into the hash table.
        search(key): Searches for a contact by name.
        print_table(): Prints the structure of the hash table.
    '''
def __init__(self, size):
        self.size = size
        self.data = [None] * size

    def hash_function(self, key):
        # Simple hash: sum of ASCII values mod table size
        total = 0
        for char in key:
            total += ord(char)
        return total % self.size

    def insert(self, key, number):
        index = self.hash_function(key)
        new_contact = Contact(key, number)
        new_node = Node(key, new_contact)

        # If bucket is empty, place node here
        if self.data[index] is None:
            self.data[index] = new_node
            return
 # Otherwise traverse linked list
        current = self.data[index]
        while current:
            # Duplicate key → update number
            if current.key == key:
                current.value.number = number
                return
            if current.next is None:
                break
            current = current.next

        # Add new node at end of chain
        current.next = new_node

    def search(self, key):
        index = self.hash_function(key)
        current = self.data[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next

        return None

      def print_table(self):
        for i in range(self.size):
            print(f"Index {i}:", end=" ")

            if self.data[i] is None:
                print("Empty")
            else:
                current = self.data[i]
                while current:
                    print(f"- {current.value}", end=" ")
                    current = current.next
                print()



# Test your hash table implementation here.  
table = HashTable(10)
table.print_table()

print("\n--- Adding Contacts ---")
table.insert("John", "909-876-1234")
table.insert("Rebecca", "111-555-0002")
table.print_table()

print("\n--- Searching for John ---")
print("Search result:", table.search("John"))

print("\n--- Testing Collisions ---")
table.insert("Amy", "111-222-3333")
table.insert("May", "222-333-1111")  # may collide depending on hash
table.print_table()

print("\n--- Updating Duplicate Key (Rebecca) ---")
table.insert("Rebecca", "999-444-9999")
table.print_table()

print("\n--- Searching for Missing Contact ---")
print(table.search("Chris"))  # None


""" Design Memo

A hash table is an ideal data structure for fast lookups because it provides, on average, O(1) time complexity for insertion, search, and updates. Instead of scanning through an entire list to find a contact, the hash table uses a hash function to compute an index based on the contact’s name. This allows the program to jump directly to the correct location in the underlying array, making lookups extremely efficient even as the dataset grows.

In this project, collisions were handled using separate chaining. Each index of the hash table stores the head of a linked list, and any additional contacts that hash to the same index are added as nodes in that list. This approach ensures that collisions do not overwrite existing data and that the table can store multiple contacts at the same index without losing information. When inserting a duplicate key, the program traverses the chain and updates the existing contact’s number instead of creating a new node.

An engineer might choose a hash table over a list when fast search and update operations are required. Lists require O(n) time to find an item, which becomes inefficient as the dataset grows. Hash tables are also preferable to trees when constant-time operations are more important than maintaining sorted order. While balanced trees provide O(log n) performance and keep data ordered, hash tables excel in scenarios like contact management systems, dictionaries, caches, and indexing, where speed and direct access are the primary goals."""


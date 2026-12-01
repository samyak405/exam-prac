class Stack:
    def __init__(self):
        self.stack = []

    def push(self, ticket_id):
        self.stack.append(ticket_id)
        print("Booked ticket ", ticket_id)

    def pop(self):
        if len(self.stack)==0:
            print("No Tickets")
        else:
            removed=self.stack.pop()
            print ("Cancelled ticket ID",removed)

    def display(self):
        if len(self.stack)== 0:
            print("No tickets to display")
        else:
            print("Ticket ID's :", self.stack)

    def search(self,key):
        if key in self.stack:
            print("Ticket found",key)
        else:
            print("No Ticket")

    def count(self):
        print("Total tickets booked:", len(self.stack))

s= Stack()
tickets = [1,2,3,4,5,6,7]
for ticket in tickets:
    s.push(ticket)

s.display()
s.search(4)
s.pop()
s.display()

s.count()

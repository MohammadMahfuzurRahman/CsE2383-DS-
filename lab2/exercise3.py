print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class TicketCounter:
    def __init__(self):
        self.items = []
    def add_customer(self, name):
        self.items.append(name)
        print(name, "joined the line.")
    def serve_customer(self):
        if self.items:
            customer = self.items.pop(0)
            print("Serving:", customer)
        else:
            print("No customers waiting.")
    def display_waiting_line(self):
        if not self.items:
            print("Waiting line is empty.")
        else:
            print("Waiting Line:")
            for customer in self.items:
                print(customer)
counter = TicketCounter()
counter.add_customer("Mahfuz")
counter.add_customer("Karim")
counter.add_customer("Rahim")
counter.display_waiting_line()
counter.serve_customer()
counter.display_waiting_line()
print('Name:Md.Mahfuzur Rahman\n ID:25203090')
class PrinterQueue:
    def __init__(self):
        self.items = []
    def add_job(self, job_id, user_name, pages):
        self.items.append((job_id, user_name, pages))
        print("Job Added Successfully.")
    def print_next_job(self):
        if self.items:
            self.items.pop(0)
            print("Next Job:",self.items)
        else:
            print("No jobs in queue.")
    def display_waiting_jobs(self):
        if not self.items:
            print("No waiting jobs.")
        else:
            print("Waiting Jobs:",self.items)
          
p = PrinterQueue()
p.add_job(101, "Mahfuz", 10)
p.add_job(102, "Rahim", 5)
p.display_waiting_jobs()
p.print_next_job()
p.display_waiting_jobs()
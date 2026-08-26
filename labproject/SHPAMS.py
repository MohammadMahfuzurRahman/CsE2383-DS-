import os
import time

PATIENT_FILE = "patients.txt"
APPOINTMENT_FILE = "appointments.txt"
LOG_FILE = "activity_log.txt"
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
def pause_and_back():
    input("\nPress Enter to go back to menu...")
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def remove(self, key_func, key_value):
        prev = None
        temp = self.head
        while temp:
            if key_func(temp.data) == key_value:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                return temp.data
            prev = temp
            temp = temp.next
        return None
    def search(self, key_func, key_value):
        temp = self.head
        while temp:
            if key_func(temp.data) == key_value:
                return temp.data
            temp = temp.next
        return None
    def to_list(self):
        result = []
        temp = self.head
        while temp:
            result.append(temp.data)
            temp = temp.next
        return result
    def __len__(self):
        return len(self.to_list())
class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, data):
        self.items.append(data)
    def dequeue(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)
    def remove(self, key_func, key_value):
        for i, item in enumerate(self.items):
            if key_func(item) == key_value:
                return self.items.pop(i)
        return None
    def is_empty(self):
        return len(self.items) == 0
    def __len__(self):
        return len(self.items)
class PriorityQueue:
    def __init__(self):
        self.items = []   
    def push(self, data, priority):
        self.items.append((priority, data))
        self.items.sort(key=lambda x: x[0])
    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)[1]
    def remove(self, key_func, key_value):
        for i, (p, data) in enumerate(self.items):
            if key_func(data) == key_value:
                self.items.pop(i)
                return data
        return None
    def is_empty(self):
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()
    def is_empty(self):
        return len(self.items) == 0
    def clear(self):
        self.items = []
    def __len__(self):
        return len(self.items)
class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None
class BST:
    def __init__(self):
        self.root = None
    def insert(self, key, data):
        self.root = self._insert(self.root, key, data)
    def _insert(self, node, key, data):
        if node is None:
            return BSTNode(key, data)
        if key < node.key:
            node.left = self._insert(node.left, key, data)
        elif key > node.key:
            node.right = self._insert(node.right, key, data)
        else:
            node.data = data
        return node
    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return node.data
            node = node.left if key < node.key else node.right
        return None
    def delete(self, key):
        self.root, found = self._delete(self.root, key)
        return found
    def _delete(self, node, key):
        if node is None:
            return node, False
        if key < node.key:
            node.left, found = self._delete(node.left, key)
        elif key > node.key:
            node.right, found = self._delete(node.right, key)
        else:
            found = True
            if node.left is None:
                return node.right, found
            if node.right is None:
                return node.left, found
            successor = node.right
            while successor.left:
                successor = successor.left
            node.key, node.data = successor.key, successor.data
            node.right, _ = self._delete(node.right, successor.key)
        return node, found
    def inorder(self):
        result = []
        def walk(node):
            if node:
                walk(node.left)
                result.append(node.data)
                walk(node.right)
        walk(self.root)
        return result
    def __len__(self):
        return len(self.inorder())
class AVLNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None
        self.height = 1
class AVLTree:
    def __init__(self):
        self.root = None
    def height(self, node):
        return node.height if node else 0
    def balance(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0
    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))
    def rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        self.update_height(y)
        self.update_height(x)
        return x
    def rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        self.update_height(x)
        self.update_height(y)
        return y
    def insert(self, key, data):
        self.root = self._insert(self.root, key, data)
    def _insert(self, node, key, data):
        if node is None:
            return AVLNode(key, data)
        if key < node.key:
            node.left = self._insert(node.left, key, data)
        elif key > node.key:
            node.right = self._insert(node.right, key, data)
        else:
            node.data = data
            return node
        self.update_height(node)
        bal = self.balance(node)
        if bal > 1 and key < node.left.key:
            return self.rotate_right(node)
        if bal < -1 and key > node.right.key:
            return self.rotate_left(node)
        if bal > 1 and key > node.left.key:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        if bal < -1 and key < node.right.key:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        return node
    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return node.data
            node = node.left if key < node.key else node.right
        return None
    def inorder(self):
        result = []
        def walk(node):
            if node:
                walk(node.left)
                result.append(node.data)
                walk(node.right)
        walk(self.root)
        return result
    def __len__(self):
        return len(self.inorder())
def quick_sort(arr, key):
    if len(arr) <= 1:
        return arr
    pivot = key(arr[len(arr) // 2])
    left = [x for x in arr if key(x) < pivot]
    middle = [x for x in arr if key(x) == pivot]
    right = [x for x in arr if key(x) > pivot]
    return quick_sort(left, key) + middle + quick_sort(right, key)
def merge_sort(arr, key):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)
    right = merge_sort(arr[mid:], key)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
SORT_CRITERIA = {
    "1": ("Consultation Fee", lambda a: a["fee"]),
    "2": ("Appointment Time", lambda a: a["time"]),
    "3": ("Patient ID", lambda a: a["patient_id"]),
    "4": ("Priority", lambda a: a["priority"]),
    "5": ("Doctor", lambda a: a["doctor"]),
    "6": ("Patient Age", lambda a: a["age"]),
}
def linear_search(arr, key, target):
    for item in arr:
        if key(item) == target:
            return item
    return None
def binary_search(sorted_arr, key, target):
    low, high = 0, len(sorted_arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if key(sorted_arr[mid]) == target:
            return sorted_arr[mid]
        elif key(sorted_arr[mid]) < target:
            low = mid + 1
        else:
            high = mid - 1
    return None
def log_action(text):
    try:
        with open(LOG_FILE, "a") as f:
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] {text}\n")
    except IOError as e:
        print(f"(warning) could not write to log file: {e}")
def save_patients_to_file(patient_list, filename=PATIENT_FILE):
    try:
        with open(filename, "w") as f:
            for p in patient_list:
                line = f"{p['id']},{p['name']},{p['age']},{p['gender']},{p['contact']}\n"
                f.write(line)
        log_action(f"Saved {len(patient_list)} patients to {filename}")
        return True
    except IOError as e:
        print(f"File error while saving patients: {e}")
        return False
def load_patients_from_file(filename=PATIENT_FILE):
    patients = []
    if not os.path.exists(filename):
        return patients
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) < 5:
                    continue
                pid, name, age, gender, contact = parts[0], parts[1], parts[2], parts[3], parts[4]
                patients.append({
                    "id": int(pid), "name": name, "age": int(age),
                    "gender": gender, "contact": contact,
                })
        log_action(f"Loaded {len(patients)} patients from {filename}")
    except IOError as e:
        print(f"File error while loading patients: {e}")
    return patients
def save_appointments_to_file(appointment_list, filename=APPOINTMENT_FILE):
    try:
        with open(filename, "w") as f:
            for a in appointment_list:
                line = (f"{a['appt_id']},{a['patient_id']},{a['patient_name']},{a['age']},"
                        f"{a['doctor']},{a['time']},{a['fee']},{a['priority']},"
                        f"{a['emergency']},{a['status']}\n")
                f.write(line)
        log_action(f"Saved {len(appointment_list)} appointments to {filename}")
        return True
    except IOError as e:
        print(f"File error while saving appointments: {e}")
        return False
def load_appointments_from_file(filename=APPOINTMENT_FILE):
    appointments = []
    if not os.path.exists(filename):
        return appointments
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) < 10:
                    continue
                appointments.append({
                    "appt_id": int(parts[0]), "patient_id": int(parts[1]),
                    "patient_name": parts[2], "age": int(parts[3]),
                    "doctor": parts[4], "time": parts[5],
                    "fee": float(parts[6]), "priority": int(parts[7]),
                    "emergency": parts[8] == "True", "status": parts[9],
                })
        log_action(f"Loaded {len(appointments)} appointments from {filename}")
    except IOError as e:
        print(f"File error while loading appointments: {e}")
    return appointments
def view_log_file(filename=LOG_FILE):
    if not os.path.exists(filename):
        print(f"No log file '{filename}' yet. Perform some actions first.")
        return
    try:
        with open(filename, "r") as f:
            content = f.read()
        print(content if content.strip() else "(log file is empty)")
    except IOError as e:
        print(f"File error while reading log: {e}")
class HospitalSystem:
    def __init__(self, auto_load=True):
        self.active_patients = LinkedList()
        self.normal_queue = Queue()
        self.emergency_queue = PriorityQueue()
        self.appointment_bst = BST()
        self.archive = LinkedList()
        self.historical_avl = AVLTree()
        self.undo_stack = Stack()
        self.redo_stack = Stack()
        self.next_patient_id = 1001
        self.next_appt_id = 5001
        if auto_load:
            self.load_all_from_file()
    def register_patient(self, name, age, gender, contact=""):
        patient = {"id": self.next_patient_id, "name": name, "age": age,
                   "gender": gender, "contact": contact}
        self.next_patient_id += 1
        self.active_patients.append(patient)
        self.undo_stack.push(("register_patient", patient))
        self.redo_stack.clear()
        log_action(f"Registered patient ID={patient['id']} Name={name}")
        return patient
    def find_patient(self, pid):
        return self.active_patients.search(lambda p: p["id"], pid)
    def book_appointment(self, patient, doctor, appt_time, fee, emergency=False):
        appt = {
            "appt_id": self.next_appt_id, "patient_id": patient["id"],
            "patient_name": patient["name"], "age": patient["age"],
            "doctor": doctor, "time": appt_time, "fee": fee,
            "priority": 1 if emergency else 5, "emergency": emergency,
            "status": "active",
        }
        self.next_appt_id += 1
        self.appointment_bst.insert(appt["appt_id"], appt)
        if emergency:
            self.emergency_queue.push(appt, appt["priority"])
        else:
            self.normal_queue.enqueue(appt)
        self.undo_stack.push(("book_appointment", appt))
        self.redo_stack.clear()
        log_action(f"Booked appointment ID={appt['appt_id']} for patient {patient['id']} "
                   f"(emergency={emergency})")
        return appt
    def register_emergency_patient(self, name, age, gender, doctor, appt_time, fee, contact=""):
        patient = self.register_patient(name, age, gender, contact)
        appt = self.book_appointment(patient, doctor, appt_time, fee, emergency=True)
        return patient, appt
    def cancel_appointment(self, appt_id):
        appt = self.appointment_bst.search(appt_id)
        if appt is None:
            return None
        self.appointment_bst.delete(appt_id)
        if appt["emergency"]:
            self.emergency_queue.remove(lambda a: a["appt_id"], appt_id)
        else:
            self.normal_queue.remove(lambda a: a["appt_id"], appt_id)
        appt["status"] = "cancelled"
        self.archive.append(appt)
        self.historical_avl.insert(appt_id, appt)
        self.undo_stack.push(("cancel_appointment", appt))
        self.redo_stack.clear()
        log_action(f"Cancelled appointment ID={appt_id}")
        return appt
    def serve_next(self):
        appt = None
        if not self.emergency_queue.is_empty():
            appt = self.emergency_queue.pop()
        elif not self.normal_queue.is_empty():
            appt = self.normal_queue.dequeue()
        if appt:
            appt["status"] = "served"
            self.appointment_bst.delete(appt["appt_id"])
            self.archive.append(appt)
            self.historical_avl.insert(appt["appt_id"], appt)
            log_action(f"Served appointment ID={appt['appt_id']} (patient {appt['patient_id']})")
        return appt
    def undo(self):
        action = self.undo_stack.pop()
        if action is None:
            return None
        kind, appt_or_patient = action
        if kind == "register_patient":
            self.active_patients.remove(lambda p: p["id"], appt_or_patient["id"])
        elif kind == "book_appointment":
            appt = appt_or_patient
            self.appointment_bst.delete(appt["appt_id"])
            if appt["emergency"]:
                self.emergency_queue.remove(lambda a: a["appt_id"], appt["appt_id"])
            else:
                self.normal_queue.remove(lambda a: a["appt_id"], appt["appt_id"])
        elif kind == "cancel_appointment":
            appt = appt_or_patient
            self.archive.remove(lambda a: a["appt_id"], appt["appt_id"])
            appt["status"] = "active"
            self.appointment_bst.insert(appt["appt_id"], appt)
            if appt["emergency"]:
                self.emergency_queue.push(appt, appt["priority"])
            else:
                self.normal_queue.enqueue(appt)
        self.redo_stack.push(action)
        log_action(f"UNDO -> {kind}")
        return kind
    def redo(self):
        action = self.redo_stack.pop()
        if action is None:
            return None
        kind, appt_or_patient = action
        if kind == "register_patient":
            self.active_patients.append(appt_or_patient)
        elif kind == "book_appointment":
            appt = appt_or_patient
            self.appointment_bst.insert(appt["appt_id"], appt)
            if appt["emergency"]:
                self.emergency_queue.push(appt, appt["priority"])
            else:
                self.normal_queue.enqueue(appt)
        elif kind == "cancel_appointment":
            appt = appt_or_patient
            self.appointment_bst.delete(appt["appt_id"])
            appt["status"] = "cancelled"
            self.archive.append(appt)
        self.undo_stack.push(action)
        log_action(f"REDO -> {kind}")
        return kind
    def save_all_to_file(self):
        save_patients_to_file(self.active_patients.to_list())
        all_appts = self.appointment_bst.inorder() + self.historical_avl.inorder()
        save_appointments_to_file(all_appts)
    def load_all_from_file(self):
        patients = load_patients_from_file()
        for p in patients:
            self.active_patients.append(p)
            if p["id"] >= self.next_patient_id:
                self.next_patient_id = p["id"] + 1
        appointments = load_appointments_from_file()
        for a in appointments:
            if a["status"] == "active":
                self.appointment_bst.insert(a["appt_id"], a)
                if a["emergency"]:
                    self.emergency_queue.push(a, a["priority"])
                else:
                    self.normal_queue.enqueue(a)
            else:
                self.archive.append(a)
                self.historical_avl.insert(a["appt_id"], a)
            if a["appt_id"] >= self.next_appt_id:
                self.next_appt_id = a["appt_id"] + 1
def print_table(rows, headers):
    if not rows:
        print("  (no records)")
        return
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))
    fmt = "  " + " | ".join("{:<" + str(w) + "}" for w in widths)
    print(fmt.format(*headers))
    print("  " + "-+-".join("-" * w for w in widths))
    for row in rows:
        print(fmt.format(*[str(c) for c in row]))
def appt_row(a):
    return [a["appt_id"], a["patient_id"], a["patient_name"], a["age"],
            a["doctor"], a["time"], a["fee"],
            "EMERGENCY" if a["emergency"] else "Normal", a["status"]]
def action_register_patient(system):
    clear_screen()
    print("=== REGISTER A NEW PATIENT ===\n")
    name = input("Patient name: ").strip()
    age = int(input("Age: ").strip())
    gender = input("Gender: ").strip()
    contact = input("Contact (optional): ").strip()
    p = system.register_patient(name, age, gender, contact)
    system.save_all_to_file()
    print(f"\n-> Registered successfully. Patient ID = {p['id']}")
    pause_and_back()
def action_add_to_queue(system):
    clear_screen()
    print("=== ADD PATIENT TO APPOINTMENT QUEUE ===\n")
    pid = int(input("Patient ID: ").strip())
    patient = system.find_patient(pid)
    if not patient:
        print("Patient not found.")
        pause_and_back()
        return
    doctor = input("Doctor: ").strip()
    appt_time = input("Appointment time: ").strip()
    fee = float(input("Consultation fee: ").strip())
    appt = system.book_appointment(patient, doctor, appt_time, fee, emergency=False)
    system.save_all_to_file()
    print(f"\n-> Added to waiting queue. Appointment ID = {appt['appt_id']}")
    pause_and_back()
def action_register_emergency(system):
    clear_screen()
    print("=== REGISTER EMERGENCY PATIENT ===\n")
    name = input("Patient name: ").strip()
    age = int(input("Age: ").strip())
    gender = input("Gender: ").strip()
    doctor = input("Doctor: ").strip()
    appt_time = input("Appointment time: ").strip()
    fee = float(input("Consultation fee: ").strip())
    patient, appt = system.register_emergency_patient(name, age, gender, doctor, appt_time, fee)
    system.save_all_to_file()
    print(f"\n-> Emergency registered. Patient ID = {patient['id']}, Appointment ID = {appt['appt_id']}")
    pause_and_back()
def action_serve_next(system):
    clear_screen()
    print("=== SERVE NEXT PATIENT ===\n")
    appt = system.serve_next()
    system.save_all_to_file()
    print(f"-> Serving: {appt}" if appt else "No patients waiting.")
    pause_and_back()
def action_book_appointment(system):
    clear_screen()
    print("=== BOOK AN APPOINTMENT ===\n")
    pid = int(input("Patient ID: ").strip())
    patient = system.find_patient(pid)
    if not patient:
        print("Patient not found.")
        pause_and_back()
        return
    doctor = input("Doctor: ").strip()
    appt_time = input("Appointment time: ").strip()
    fee = float(input("Consultation fee: ").strip())
    emergency = input("Emergency? (y/n): ").strip().lower() == "y"
    appt = system.book_appointment(patient, doctor, appt_time, fee, emergency)
    system.save_all_to_file()
    print(f"\n-> Booked. Appointment ID = {appt['appt_id']}")
    pause_and_back()
def action_cancel_appointment(system):
    clear_screen()
    print("=== CANCEL AN APPOINTMENT ===\n")
    aid = int(input("Appointment ID to cancel: ").strip())
    appt = system.cancel_appointment(aid)
    system.save_all_to_file()
    print(f"\n-> Cancelled: {appt}" if appt else "\nAppointment not found (active).")
    pause_and_back()
def action_search_patient(system):
    clear_screen()
    print("=== SEARCH FOR A PATIENT ===\n")
    pid = int(input("Patient ID to search: ").strip())
    start = time.perf_counter()
    patient = system.find_patient(pid)
    elapsed = (time.perf_counter() - start) * 1000
    print()
    print(patient if patient else "Not found.")
    print(f"(linked list search took {elapsed:.4f} ms)")
    pause_and_back()
def action_search_appointment(system):
    clear_screen()
    print("=== SEARCH FOR AN APPOINTMENT ===\n")
    aid = int(input("Appointment ID to search (active): ").strip())
    start = time.perf_counter()
    appt = system.appointment_bst.search(aid)
    elapsed = (time.perf_counter() - start) * 1000
    print()
    print(appt if appt else "Not found among active appointments.")
    print(f"(BST search took {elapsed:.4f} ms)")
    pause_and_back()
def action_display_active_patients(system):
    clear_screen()
    print("=== ACTIVE PATIENTS ===\n")
    headers = ["ID", "Name", "Age", "Gender", "Contact"]
    rows = [[p["id"], p["name"], p["age"], p["gender"], p["contact"]]
            for p in system.active_patients.to_list()]
    print_table(rows, headers)
    print(f"\nTotal active patients: {len(system.active_patients)}")
    pause_and_back()
def action_display_history(system):
    clear_screen()
    print("=== CANCELLED / HISTORICAL APPOINTMENTS ===\n")
    headers = ["ApptID", "PatID", "Name", "Age", "Doctor", "Time", "Fee", "Type", "Status"]
    rows = [appt_row(a) for a in system.historical_avl.inorder()]
    print_table(rows, headers)
    print(f"\nTotal historical/cancelled records: {len(system.historical_avl)}")
    pause_and_back()
def action_sort_records(system):
    clear_screen()
    print("=== SORT APPOINTMENT RECORDS ===\n")
    print("Sort by: " + ", ".join(f"{k}={v[0]}" for k, v in SORT_CRITERIA.items()))
    crit = input("Choice: ").strip()
    if crit not in SORT_CRITERIA:
        print("Invalid choice.")
        pause_and_back()
        return
    label, key_func = SORT_CRITERIA[crit]
    algo = input("Algorithm (quick/merge): ").strip().lower()
    data = system.appointment_bst.inorder()
    start = time.perf_counter()
    sorted_data = quick_sort(data, key_func) if algo == "quick" else merge_sort(data, key_func)
    elapsed = (time.perf_counter() - start) * 1000
    clear_screen()
    print(f"=== SORTED BY {label.upper()} ({algo}-sort) ===\n")
    headers = ["ApptID", "PatID", "Name", "Age", "Doctor", "Time", "Fee", "Type", "Status"]
    print_table([appt_row(a) for a in sorted_data], headers)
    print(f"\nSorted in {elapsed:.4f} ms")
    pause_and_back()
def action_undo(system):
    clear_screen()
    print("=== UNDO LAST OPERATION ===\n")
    kind = system.undo()
    system.save_all_to_file()
    print(f"-> Undid: {kind}" if kind else "Nothing to undo.")
    pause_and_back()
def action_redo(system):
    clear_screen()
    print("=== REDO LAST UNDONE OPERATION ===\n")
    kind = system.redo()
    system.save_all_to_file()
    print(f"-> Redid: {kind}" if kind else "Nothing to redo.")
    pause_and_back()
def action_manual_save(system):
    clear_screen()
    print("=== SAVE ALL DATA TO FILE ===\n")
    system.save_all_to_file()
    print("-> All data manually saved to file.")
    pause_and_back()
def action_manual_load(system):
    clear_screen()
    print("=== LOAD ALL DATA FROM FILE ===\n")
    system.load_all_from_file()
    print("-> Data reloaded from file.")
    pause_and_back()
def action_view_log(system):
    clear_screen()
    print("=== ACTIVITY LOG ===\n")
    view_log_file()
    pause_and_back()
MENU = """
==================================================================
   SMART HOSPITAL PATIENT & APPOINTMENT MANAGEMENT SYSTEM
==================================================================
 1. Register a new patient
 2. Add patient to appointment queue (normal booking)
 3. Register emergency patient
 4. Serve the next patient
 5. Book an appointment
 6. Cancel an appointment
 7. Search for a patient
 8. Search for an appointment
 9. Display active patients
10. Display cancelled/historical appointments
11. Sort appointment records
12. Undo an operation
13. Redo an operation
14. Save all data to file (manual)
15. Load all data from file (manual)
16. View activity log file
17. Exit
==================================================================
"""
MENU_ACTIONS = {
    "1": action_register_patient,
    "2": action_add_to_queue,
    "3": action_register_emergency,
    "4": action_serve_next,
    "5": action_book_appointment,
    "6": action_cancel_appointment,
    "7": action_search_patient,
    "8": action_search_appointment,
    "9": action_display_active_patients,
    "10": action_display_history,
    "11": action_sort_records,
    "12": action_undo,
    "13": action_redo,
    "14": action_manual_save,
    "15": action_manual_load,
    "16": action_view_log,
}
def main():
    system = HospitalSystem()
    while True:
        clear_screen()
        print(MENU)
        print(f"(Active patients: {len(system.active_patients)} | "
              f"Active appointments: {len(system.appointment_bst)} | "
              f"Historical: {len(system.historical_avl)})")
        choice = input("\nSelect an option (1-17): ").strip()
        if choice == "17":
            clear_screen()
            system.save_all_to_file()
            print("All data saved. Exiting. Goodbye!")
            break
        action = MENU_ACTIONS.get(choice)
        if action is None:
            clear_screen()
            print("Invalid choice, please select 1-17.")
            pause_and_back()
            continue

        try:
            action(system)   
        except ValueError as e:
            clear_screen()
            print(f"Input error: {e}")
            pause_and_back()
        except Exception as e:
            clear_screen()
            print(f"Error: {e}")
            pause_and_back()
if __name__ == "__main__":
    main()
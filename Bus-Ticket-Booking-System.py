import tkinter as tk
from tkinter import messagebox
import datetime

# Initial data
seats = 30
ticket_price = 150
passengers = []

# Functions
def book_ticket():
    global seats
    if seats <= 0:
        messagebox.showerror("No Seats", "❌ Sorry, no seats available!")
        return

    name = entry_name.get()
    age = entry_age.get()
    gender = gender_var.get()
    tickets = entry_tickets.get()

    if not name or not age or not gender or not tickets:
        messagebox.showwarning("Input Error", "⚠️ Please fill all details.")
        return

    try:
        age = int(age)
        tickets = int(tickets)
    except ValueError:
        messagebox.showerror("Invalid Input", "⚠️ Age and Tickets must be numbers.")
        return

    if tickets > seats:
        messagebox.showerror("Not Enough Seats", f"Only {seats} seats available.")
        return

    total_cost = tickets * ticket_price
    time_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    passenger = {
        "name": name,
        "age": age,
        "gender": gender,
        "tickets": tickets,
        "amount": total_cost,
        "time": time_now
    }
    passengers.append(passenger)

    # Update seats
    seats_left = seats - tickets
    update_seats(seats_left)

    # Show receipt
    receipt = f"""
    🎟️ TICKET RECEIPT 🎟️
    ----------------------------
    Name       : {name}
    Age        : {age}
    Gender     : {gender}
    Tickets    : {tickets}
    Amount Paid: ₹{total_cost}
    Booking On : {time_now}
    ----------------------------
    Seats Left : {seats_left}
    """
    messagebox.showinfo("Ticket Receipt", receipt)

def update_seats(new_value):
    global seats
    seats = new_value
    lbl_seats.config(text=f"🪑 Available Seats: {seats}")

def show_passengers():
    if not passengers:
        messagebox.showinfo("Passengers", "No bookings yet.")
        return
    details = "\n".join([f"{i+1}. {p['name']} ({p['tickets']} tickets) - ₹{p['amount']}"
                         for i, p in enumerate(passengers)])
    messagebox.showinfo("Passenger List", details)

# GUI
root = tk.Tk()
root.title("Railway / Bus Ticket Booking System")
root.geometry("400x400")

# Input fields
tk.Label(root, text="Passenger Name:").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Age:").pack()
entry_age = tk.Entry(root)
entry_age.pack()

tk.Label(root, text="Gender:").pack()
gender_var = tk.StringVar()
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male").pack()
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").pack()

tk.Label(root, text="Number of Tickets:").pack()
entry_tickets = tk.Entry(root)
entry_tickets.pack()

# Buttons
tk.Button(root, text="Book Ticket", command=book_ticket).pack(pady=5)
tk.Button(root, text="Show Passengers", command=show_passengers).pack(pady=5)
lbl_seats = tk.Label(root, text=f"🪑 Available Seats: {seats}")
lbl_seats.pack(pady=10)
tk.Button(root, text="Exit", command=root.quit).pack(pady=5)

root.mainloop()


import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from airport import Airport
from reports import generate_report
from gates import get_available_gates
from runway import get_runway_status
from config import GATES, RUNWAYS


airport = Airport()

BG = "#FAFAFA"
WHITE = "#FFFFFF"
BLACK = "#111111"
SLATE = "#64748B"
BORDER = "#E2E8F0"
NAVY = "#17324D"
GREEN = "#47745B"
ORANGE = "#A66A32"
RED = "#A4443F"


root = tk.Tk()
root.title("Airport Operations | Simulator")
root.geometry("1350x820")
root.minsize(1050, 700)
root.configure(bg=BG)

root.option_add("*Font", "Arial 10")

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=BLACK,
    fieldbackground=WHITE,
    rowheight=39,
    font=("Arial", 10),
    borderwidth=0
)

style.configure(
    "Treeview.Heading",
    background=BG,
    foreground=SLATE,
    font=("Arial", 9, "bold"),
    padding=(8, 12),
    relief="flat"
)

style.map(
    "Treeview",
    background=[("selected", "#E8EDF2")],
    foreground=[("selected", BLACK)]
)

style.configure(
    "TCombobox",
    padding=7,
    fieldbackground=WHITE,
    background=WHITE,
    foreground=BLACK,
    arrowcolor=NAVY
)


# HEADER

header = tk.Frame(root, bg=WHITE, height=76)
header.pack(fill="x")
header.pack_propagate(False)

header_left = tk.Frame(header, bg=WHITE)
header_left.pack(side="left", padx=35)

tk.Label(
    header_left,
    text="AIRPORT / 01",
    bg=WHITE,
    fg=NAVY,
    font=("Consolas", 10, "bold")
).pack(anchor="w", pady=(15, 3))

tk.Label(
    header_left,
    text="Operations Control",
    bg=WHITE,
    fg=BLACK,
    font=("Georgia", 19)
).pack(anchor="w")

header_right = tk.Frame(header, bg=WHITE)
header_right.pack(side="right", padx=35)

tk.Label(
    header_right,
    text="AIRPORT MANAGEMENT SYSTEM",
    bg=WHITE,
    fg=SLATE,
    font=("Consolas", 9)
).pack(anchor="e", pady=(19, 3))

clock_label = tk.Label(
    header_right,
    text="",
    bg=WHITE,
    fg=BLACK,
    font=("Consolas", 10)
)
clock_label.pack(anchor="e")


def update_clock():
    clock_label.config(
        text=datetime.now().strftime("%d %b %Y   %H:%M:%S")
    )
    root.after(1000, update_clock)


tk.Frame(root, bg=BORDER, height=1).pack(fill="x")


# MAIN AREA

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=30, pady=18)

page_heading = tk.Frame(main, bg=BG)
page_heading.pack(fill="x", pady=(0, 15))

tk.Label(
    page_heading,
    text="Flight operations",
    bg=BG,
    fg=BLACK,
    font=("Georgia", 25)
).pack(side="left")

tk.Label(
    page_heading,
    text="LIVE SIMULATION",
    bg=BG,
    fg=NAVY,
    font=("Consolas", 9, "bold")
).pack(side="right", pady=12)


# STATISTICS

stats = tk.Frame(main, bg=BG)
stats.pack(fill="x", pady=(0, 18))

stat_names = [
    "TOTAL FLIGHTS",
    "PASSENGERS",
    "ON TIME",
    "DELAYED",
    "GATES AVAILABLE"
]

stat_values = {}

for index, name in enumerate(stat_names):
    stats.grid_columnconfigure(index, weight=1)

    section = tk.Frame(
        stats,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    section.grid(
        row=0,
        column=index,
        sticky="nsew",
        padx=4
    )

    tk.Label(
        section,
        text=name,
        bg=WHITE,
        fg=SLATE,
        font=("Consolas", 8, "bold")
    ).pack(anchor="w", padx=12, pady=(12, 5))

    value = tk.Label(
        section,
        text="0",
        bg=WHITE,
        fg=BLACK,
        font=("Georgia", 23)
    )

    value.pack(anchor="w", padx=12, pady=(0, 12))
    stat_values[name] = value


# FLIGHT TABLE HEADING

table_heading = tk.Frame(main, bg=BG)
table_heading.pack(fill="x", pady=(0, 8))

tk.Label(
    table_heading,
    text="Flight schedule",
    bg=BG,
    fg=BLACK,
    font=("Georgia", 16)
).pack(side="left")

flight_count = tk.Label(
    table_heading,
    text="0 RECORDS",
    bg=BG,
    fg=SLATE,
    font=("Consolas", 9)
)
flight_count.pack(side="right", pady=5)


# BUTTON DESIGN

def create_button(parent, text, command, primary=False):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=NAVY if primary else WHITE,
        fg=WHITE if primary else BLACK,
        activebackground=NAVY if primary else "#F1F5F9",
        activeforeground=WHITE if primary else BLACK,
        font=("Arial", 9, "bold"),
        relief="flat",
        bd=0,
        padx=13,
        pady=10,
        cursor="hand2"
    )


# ADD FLIGHT WINDOW

def add_flight():
    window = tk.Toplevel(root)
    window.title("Add Flight")
    window.geometry("430x650")
    window.configure(bg=WHITE)
    window.resizable(False, False)
    window.transient(root)
    window.grab_set()

    tk.Label(
        window,
        text="NEW FLIGHT",
        bg=WHITE,
        fg=NAVY,
        font=("Consolas", 9, "bold")
    ).pack(anchor="w", padx=28, pady=(20, 5))

    tk.Label(
        window,
        text="Flight details",
        bg=WHITE,
        fg=BLACK,
        font=("Georgia", 22)
    ).pack(anchor="w", padx=28, pady=(0, 12))

    fields = {}

    def create_field(label, options=None):
        tk.Label(
            window,
            text=label,
            bg=WHITE,
            fg=SLATE,
            font=("Arial", 9, "bold")
        ).pack(anchor="w", padx=28, pady=(7, 3))

        if options:
            field = ttk.Combobox(
                window,
                values=options,
                state="readonly",
                width=35
            )
            field.set(options[0])
        else:
            field = tk.Entry(
                window,
                bg=BG,
                fg=BLACK,
                relief="flat",
                highlightthickness=1,
                highlightbackground=BORDER,
                font=("Arial", 10)
            )

        field.pack(fill="x", padx=28, ipady=6)
        fields[label] = field

    create_field("Airline")
    create_field("Destination")
    create_field("Flight time (HH:MM)")
    create_field("Flight type", ["Departure", "Arrival"])
    create_field("Passengers")
    create_field("Gate", ["Auto Assign"] + GATES)
    create_field("Runway", ["Auto Assign"] + RUNWAYS)

    def save():
        airline = fields["Airline"].get().strip()
        destination = fields["Destination"].get().strip()
        flight_time = fields["Flight time (HH:MM)"].get().strip()
        flight_type = fields["Flight type"].get()
        passengers_text = fields["Passengers"].get().strip()
        gate_choice = fields["Gate"].get()
        runway_choice = fields["Runway"].get()

        if not airline or not destination or not flight_time or not passengers_text:
            messagebox.showwarning(
                "Missing information",
                "Please complete all fields.",
                parent=window
            )
            return

        try:
            datetime.strptime(flight_time, "%H:%M")
            passengers = int(passengers_text)

            if not 1 <= passengers <= 500:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid information",
                "Enter a valid time and passenger count between 1 and 500.",
                parent=window
            )
            return

        flight = airport.add_new_flight(
            airline,
            destination,
            flight_time,
            flight_type,
            passengers,
            gate_choice,
            runway_choice
        )

        refresh()
        window.destroy()

        messagebox.showinfo(
            "Flight added",
            f"Flight {flight['id']} has been added."
        )

    create_button(
        window,
        "SAVE FLIGHT",
        save,
        True
    ).pack(fill="x", padx=28, pady=18)


# SIMULATION

def simulate():
    scenario = scenario_box.get()

    if not scenario:
        return

    results = airport.simulate(scenario)
    refresh()

    messagebox.showinfo(
        "Simulation",
        f"Scenario: {scenario}\n"
        f"Flights processed: {len(results)}"
    )


# COMPLETE FLIGHT

def complete_flight():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Select flight",
            "Select a flight from the schedule."
        )
        return

    flight_id = tree.item(selected[0])["values"][0]

    if airport.complete_flight(flight_id):
        refresh()


# REMOVE FLIGHT

def remove_flight():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Select flight",
            "Select a flight from the schedule."
        )
        return

    flight_id = tree.item(selected[0])["values"][0]

    if messagebox.askyesno(
        "Remove flight",
        f"Remove {flight_id} from the schedule?"
    ):
        airport.remove_flight(flight_id)
        refresh()


# REPORT WINDOW

def show_report():
    report = airport.get_report()
    runways = get_runway_status(airport.flights)

    window = tk.Toplevel(root)
    window.title("Airport Report")
    window.geometry("430x480")
    window.configure(bg=WHITE)
    window.resizable(False, False)

    tk.Label(
        window,
        text="OPERATIONS / REPORT",
        bg=WHITE,
        fg=NAVY,
        font=("Consolas", 9, "bold")
    ).pack(anchor="w", padx=25, pady=(25, 8))

    tk.Label(
        window,
        text="Airport performance",
        bg=WHITE,
        fg=BLACK,
        font=("Georgia", 21)
    ).pack(anchor="w", padx=25, pady=(0, 18))

    details = [
        ("Total flights", report["total"]),
        ("Completed", report["completed"]),
        ("On time", report["on_time"]),
        ("Delayed", report["delayed"]),
        ("Waiting", report["waiting"]),
        ("Passengers", report["passengers"]),
        ("Average delay", f'{report["average_delay"]} min'),
        ("Runway 1", runways["Runway 1"]),
        ("Runway 2", runways["Runway 2"])
    ]

    for label, value in details:
        line = tk.Frame(window, bg=WHITE)
        line.pack(fill="x", padx=25, pady=7)

        tk.Label(
            line,
            text=label,
            bg=WHITE,
            fg=SLATE,
            font=("Arial", 10)
        ).pack(side="left")

        tk.Label(
            line,
            text=str(value),
            bg=WHITE,
            fg=BLACK,
            font=("Consolas", 10, "bold")
        ).pack(side="right")

        tk.Frame(
            window,
            bg=BORDER,
            height=1
        ).pack(fill="x", padx=25)


# CONTROLS

controls = tk.Frame(main, bg=BG)
controls.pack(fill="x", pady=(0, 12))

create_button(
    controls,
    "+ ADD FLIGHT",
    add_flight,
    True
).pack(side="left", padx=(0, 7))

create_button(
    controls,
    "COMPLETE",
    complete_flight
).pack(side="left", padx=4)

create_button(
    controls,
    "REMOVE",
    remove_flight
).pack(side="left", padx=4)

scenario_box = ttk.Combobox(
    controls,
    values=[
        "Normal Operations",
        "Bad Weather",
        "Flight Congestion",
        "Passenger Rush",
        "Runway Maintenance"
    ],
    state="readonly",
    width=21
)

scenario_box.set("Normal Operations")
scenario_box.pack(side="left", padx=(12, 7), ipady=5)

create_button(
    controls,
    "RUN SIMULATION",
    simulate,
    True
).pack(side="left", padx=4)

create_button(
    controls,
    "REPORT",
    show_report
).pack(side="right")


# FLIGHT TABLE

table_container = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)
table_container.pack(fill="both", expand=True)

columns = (
    "ID",
    "AIRLINE",
    "DESTINATION",
    "TIME",
    "TYPE",
    "PASSENGERS",
    "STATUS",
    "GATE",
    "RUNWAY",
    "DELAY"
)

tree = ttk.Treeview(
    table_container,
    columns=columns,
    show="headings",
    selectmode="browse"
)

widths = {
    "ID": 75,
    "AIRLINE": 115,
    "DESTINATION": 120,
    "TIME": 75,
    "TYPE": 85,
    "PASSENGERS": 90,
    "STATUS": 115,
    "GATE": 85,
    "RUNWAY": 95,
    "DELAY": 80
}

for column in columns:
    tree.heading(column, text=column)
    tree.column(
        column,
        width=widths[column],
        minwidth=60,
        anchor="center"
    )

tree.tag_configure("Delayed", foreground=ORANGE)
tree.tag_configure("On Time", foreground=GREEN)
tree.tag_configure("Completed", foreground=SLATE)
tree.tag_configure("Waiting for Gate", foreground=RED)

scrollbar = ttk.Scrollbar(
    table_container,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


# REFRESH TABLE AND STATISTICS

def refresh():
    for item in tree.get_children():
        tree.delete(item)

    for flight in airport.flights:
        status = flight["status"]

        tree.insert(
            "",
            "end",
            values=(
                flight["id"],
                flight["airline"],
                flight["destination"],
                flight["time"],
                flight["type"],
                flight["passengers"],
                status.upper(),
                flight["gate"],
                flight["runway"],
                str(flight["delay"]) + " MIN"
            ),
            tags=(status,)
        )

    report = generate_report(airport.flights)

    stat_values["TOTAL FLIGHTS"].config(
        text=report["total"]
    )

    stat_values["PASSENGERS"].config(
        text=report["passengers"]
    )

    stat_values["ON TIME"].config(
        text=report["on_time"]
    )

    stat_values["DELAYED"].config(
        text=report["delayed"]
    )

    stat_values["GATES AVAILABLE"].config(
        text=get_available_gates(airport.flights)
    )

    flight_count.config(
        text=f"{report['total']} RECORDS"
    )


# FOOTER

footer = tk.Frame(root, bg=WHITE, height=35)
footer.pack(fill="x", side="bottom")
footer.pack_propagate(False)

tk.Label(
    footer,
    text="AIRPORT OPERATIONS SIMULATOR",
    bg=WHITE,
    fg=SLATE,
    font=("Consolas", 8)
).pack(side="left", padx=35, pady=10)

tk.Label(
    footer,
    text="SYSTEM STATUS: READY",
    bg=WHITE,
    fg=GREEN,
    font=("Consolas", 8, "bold")
).pack(side="right", padx=35, pady=10)


refresh()
update_clock()
root.mainloop()

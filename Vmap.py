import tkinter as tk

campus = {
    "Block A ": {"Floor": ["Office", "Chess Area", "Accounts Department"]},
    "Block B - BIOMEDICAL Department": {
        "Floor 1": ["F101", "F102", "F103"],
        "Floor 2": ["F201", "F202", "F203"],
        "Floor 3": ["F301", "F302", "F303"],
    },
    "Block C ": {
        "Floor 1": ["Canteen"],
        "Floor 2": ["V Lounge"],
        "Floor 3": ["C301", "C302", "C303"],
    },
    "Block D - FE Department": {
        "Floor 1": ["FE Department", "Meeting Room", "D103"],
        "Floor 2": ["D201", "D202", "D203"],
        "Floor 3": ["D301", "D302", "D303"],
    },
    "Block E - New Block": {
        "Labs": {
            "CC Lab": {"Computers": 50},
            "Apple Lab": {"MacBooks": 20},
            "Library": {"Books": 200}
        }
    },
    "Block F - EXCS Department": {
        "Floor 1": ["EXCS Department", "F102"],
        "Floor 2": ["F201", "F202", "F203"],
        "Floor 3": ["F301", "F302", "F303"],
    },
    "Block M - COMPUTER Department": {
        "Floor 1": ["Placement Department"],
        "Floor 2": ["M201", "AI Lab", "M203"],
        "Floor 3": ["Computer Department", "M302", "M303", "AI Lab (30 PCs)"],
        "Floor 4": ["EG Lab (20 PCs)"],
        "Floor 5": ["M501", "M502"],
        "Floor 6": ["M601", "M602"],
        "Floor 7": ["M701", "M702"]
    },
    "Basement": {
        "Labs": {
            "L05 - Python & DS Lab": {"Computers": 40},
            "L14 - EDC Lab": {
                "Resistors": 100,
                "Breadboards": 40,
                "PCBs": 16,
                "Capacitors": 30
            },
            "ECA Lab": {"PCs": 20, "Hardware Setups": 20},
            "Physics & Chemistry Lab": {"Chemicals": 20, "Hardware Ports": 20}
        }
    }
}

def show_welcome_page():
    welcome_window = tk.Toplevel(root)
    welcome_window.title("Welcome Page")
    welcome_window.geometry("900x600")
    welcome_window.configure(bg="#dbeafe")

    tk.Label(
        welcome_window,
        text="WELCOME TO VIDYALANKAR INSTITUTE OF TECHNOLOGY",
        font=("Arial", 20, "bold"),
        bg="#dbeafe",
        fg="#003366"
    ).pack(pady=80)

    tk.Button(
        welcome_window,
        text="Explore Campus",
        width=20,
        height=2,
        bg="#007acc",
        fg="white",
        font=("Arial", 12, "bold"),
        command=lambda: [welcome_window.destroy(), show_main_map()]
    ).pack(pady=20)

    tk.Button(
        welcome_window,
        text="Exit",
        width=20,
        height=2,
        bg="red",
        fg="white",
        font=("Arial", 12, "bold"),
        command=root.destroy
    ).pack(pady=20)

def show_main_map():
    main_window = tk.Toplevel(root)
    main_window.title("Campus V-MAP")
    main_window.geometry("900x600")
    main_window.configure(bg="#f5f5f5")

    tk.Label(
        main_window,
        text="Campus V-MAP",
        font=("Arial", 20, "bold"),
        bg="#f5f5f5"
    ).pack(pady=20)

    button_frame = tk.Frame(main_window, bg="#f5f5f5")
    button_frame.pack(pady=10)

    blocks = list(campus.keys())
    for i, block in enumerate(blocks):
        r, c = divmod(i, 3)
        tk.Button(
            button_frame,
            text=block,
            width=25,
            height=2,
            bg="#007acc",
            fg="white",
            command=lambda b=block: show_block(b)
        ).grid(row=r, column=c, padx=10, pady=10)

    tk.Button(
        main_window,
        text="Back",
        command=main_window.destroy,
        bg="#555",
        fg="white",
        width=20
    ).pack(pady=20)

    tk.Label(
        main_window,
        text="Prepared by Arya Nalavade, Niyati More, Bhavika Yashwantrao",
        font=("Arial", 12, "italic"),
        bg="#f5f5f5",
        fg="#555555"
    ).pack(side="bottom", pady=10)

def show_block(block_name):
    block_window = tk.Toplevel(root)
    block_window.title(block_name)
    tk.Label(block_window, text=block_name, font=("Arial", 16, "bold")).pack(pady=10)

    if block_name == "Block E - New Block":
        for lab in campus[block_name]["Labs"]:
            tk.Button(
                block_window,
                text=lab,
                width=25,
                height=2,
                bg="#00a36c",
                fg="white",
                command=lambda l=lab: show_lab_materials_blockE(block_name, l)
            ).pack(pady=5)
    elif block_name == "Basement":
        for lab in campus[block_name]["Labs"]:
            tk.Button(
                block_window,
                text=lab,
                width=25,
                height=2,
                bg="#00a36c",
                fg="white",
                command=lambda l=lab, b=block_name: show_lab_materials(b, l)
            ).pack(pady=5)
    else:
        for floor in campus[block_name]:
            tk.Button(
                block_window,
                text=floor,
                width=20,
                height=2,
                command=lambda f=floor, b=block_name: show_rooms(b, f)
            ).pack(pady=5)

    tk.Button(block_window, text="Back", command=block_window.destroy).pack(pady=10)

def show_rooms(block_name, floor_name):
    room_window = tk.Toplevel(root)
    room_window.title(f"{block_name} - {floor_name}")
    tk.Label(room_window, text=f"{block_name} → {floor_name}", font=("Arial", 14, "bold")).pack(pady=10)

    for room in campus[block_name][floor_name]:
        tk.Label(room_window, text=room, font=("Arial", 12)).pack()

    tk.Button(room_window, text="Back", command=room_window.destroy).pack(pady=10)

def show_lab_materials(block_name, lab_name):
    lab_window = tk.Toplevel(root)
    lab_window.title(lab_name)
    tk.Label(lab_window, text=f"{block_name} → {lab_name}", font=("Arial", 14, "bold")).pack(pady=10)

    materials = campus[block_name]["Labs"][lab_name]
    for item, qty in materials.items():
        tk.Label(lab_window, text=f"{item}: {qty}", font=("Arial", 12)).pack(pady=3)

    tk.Button(lab_window, text="Back", command=lab_window.destroy).pack(pady=10)

def show_lab_materials_blockE(block_name, lab_name):
    lab_window = tk.Toplevel(root)
    lab_window.title(lab_name)
    tk.Label(lab_window, text=f"{block_name} → {lab_name}", font=("Arial", 14, "bold")).pack(pady=10)

    materials = campus[block_name]["Labs"][lab_name]
    for item, qty in materials.items():
        tk.Label(lab_window, text=f"{item}: {qty}", font=("Arial", 12)).pack(pady=3)

    tk.Button(lab_window, text="Back", command=lab_window.destroy).pack(pady=10)

root = tk.Tk()
root.withdraw()
show_welcome_page()
root.mainloop()
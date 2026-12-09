import random
import tkinter as tk
from tkinter import messagebox

TYPE_CHART = {
    ("Fire", "Grass"): 2.0,
    ("Fire", "Ice"): 2.0,
    ("Fire", "Water"): 0.5,
    ("Fire", "Fire"): 0.5,
    ("Water", "Fire"): 2.0,
    ("Water", "Grass"): 0.5,
    ("Water", "Water"): 0.5,
    ("Grass", "Water"): 2.0,
    ("Grass", "Fire"): 0.5,
    ("Grass", "Grass"): 0.5,
    ("Grass", "Flying"): 0.5,
    ("Electric", "Water"): 2.0,
    ("Electric", "Flying"): 2.0,
    ("Electric", "Grass"): 0.5,
    ("Electric", "Electric"): 0.5,
    ("Ice", "Grass"): 2.0,
    ("Ice", "Flying"): 2.0,
    ("Ice", "Fire"): 0.5,
    ("Ice", "Water"): 0.5,
    ("Ice", "Ice"): 0.5,
    ("Flying", "Grass"): 2.0,
    ("Flying", "Electric"): 0.5,
    ("Psychic", "Psychic"): 0.5,
    ("Dark", "Psychic"): 2.0,
    ("Ghost", "Psychic"): 2.0,
}

POKEMON = {
    "Articuno": {
        "type": "Ice",
        "max_hp": 290,
        "moves": {
            "Drill Peck": ("Flying", 80),
            "Ice Beam": ("Ice", 90),
            "Blizzard": ("Ice", 110),
            "Hyper Beam": ("Normal", 120),
        },
    },
    "Zapdos": {
        "type": "Electric",
        "max_hp": 290,
        "moves": {
            "Drill Peck": ("Flying", 80),
            "Thunderbolt": ("Electric", 90),
            "Thunder": ("Electric", 110),
            "Hyper Beam": ("Normal", 120),
        },
    },
    "Moltres": {
        "type": "Fire",
        "max_hp": 290,
        "moves": {
            "Sky Attack": ("Flying", 100),
            "Flamethrower": ("Fire", 90),
            "Fire Blast": ("Fire", 110),
            "Hyper Beam": ("Normal", 120),
        },
    },
    "Mewtwo": {
        "type": "Psychic",
        "max_hp": 322,
        "moves": {
            "Swift": ("Normal", 60),
            "Shadow Ball": ("Ghost", 80),
            "Psychic": ("Psychic", 90),
            "Psystrike": ("Psychic", 100),
        },
    },
    "Mew": {
        "type": "Psychic",
        "max_hp": 310,
        "moves": {
            "Dark Pulse": ("Dark", 80),
            "Thunderbolt": ("Electric", 90),
            "Psychic": ("Psychic", 90),
            "Fire Blast": ("Fire", 110),
        },
    },
}


class PokemonBattleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gen 1 Legendary Pokemon Battle")
        self.root.geometry("540x480")
        self.root.resizable(False, False)

        self.is_multiplayer = False
        self.p1 = None
        self.p2 = None
        self.active_player = 1
        self.turn = 1

        self.show_setup_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_setup_screen(self):
        self.clear_screen()

        tk.Label(
            self.root, text="Gen 1 Legendary Battle", font=("Arial", 18, "bold")
        ).pack(pady=15)

        mode_frame = tk.Frame(self.root)
        mode_frame.pack(pady=5)
        self.mode_var = tk.StringVar(value="1")
        tk.Radiobutton(
            mode_frame,
            text="1 Player (vs Computer)",
            variable=self.mode_var,
            value="1",
            command=self.toggle_p2_menu,
        ).pack(side="left", padx=10)
        tk.Radiobutton(
            mode_frame,
            text="2 Players (Local)",
            variable=self.mode_var,
            value="2",
            command=self.toggle_p2_menu,
        ).pack(side="left", padx=10)

        names = list(POKEMON.keys())

        tk.Label(self.root, text="Player 1 Pokemon:", font=("Arial", 11, "bold")).pack(
            pady=(15, 2)
        )
        self.p1_var = tk.StringVar(value=names[0])
        tk.OptionMenu(self.root, self.p1_var, *names).pack()

        self.p2_label_widget = tk.Label(
            self.root,
            text="Player 2 Pokemon (Ignored in 1P):",
            font=("Arial", 11, "bold"),
        )
        self.p2_label_widget.pack(pady=(15, 2))
        self.p2_var = tk.StringVar(value=names[3])
        self.p2_menu = tk.OptionMenu(self.root, self.p2_var, *names)
        self.p2_menu.config(state="disabled")
        self.p2_menu.pack()

        tk.Button(
            self.root,
            text="Start Battle",
            font=("Arial", 12, "bold"),
            width=16,
            command=self.start_battle,
        ).pack(pady=25)

    def toggle_p2_menu(self):
        if self.mode_var.get() == "2":
            self.p2_menu.config(state="normal")
        else:
            self.p2_menu.config(state="disabled")

    def start_battle(self):
        self.is_multiplayer = self.mode_var.get() == "2"
        p1_name = self.p1_var.get()

        if self.is_multiplayer:
            p2_name = self.p2_var.get()
            p2_owner = "Player 2"
        else:
            choices = [n for n in POKEMON if n != p1_name]
            p2_name = random.choice(choices)
            p2_owner = "Computer"

        self.p1 = {
            "owner": "Player 1",
            "name": p1_name,
            "type": POKEMON[p1_name]["type"],
            "max_hp": POKEMON[p1_name]["max_hp"],
            "hp": POKEMON[p1_name]["max_hp"],
            "moves": POKEMON[p1_name]["moves"],
        }
        self.p2 = {
            "owner": p2_owner,
            "name": p2_name,
            "type": POKEMON[p2_name]["type"],
            "max_hp": POKEMON[p2_name]["max_hp"],
            "hp": POKEMON[p2_name]["max_hp"],
            "moves": POKEMON[p2_name]["moves"],
        }

        self.active_player = 1
        self.turn = 1
        self.build_battle_screen()

    def build_battle_screen(self):
        self.clear_screen()

        status_frame = tk.Frame(self.root)
        status_frame.pack(fill="x", padx=20, pady=10)

        p1_box = tk.LabelFrame(
            status_frame,
            text=f"{self.p1['owner']}: {self.p1['name']} ({self.p1['type']})",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=8,
        )
        p1_box.pack(side="left", expand=True, fill="both", padx=5)
        self.p1_hp_label = tk.Label(p1_box, font=("Arial", 11))
        self.p1_hp_label.pack()
        self.p1_bar = tk.Canvas(p1_box, width=180, height=16, bg="#ddd")
        self.p1_bar.pack(pady=4)

        p2_box = tk.LabelFrame(
            status_frame,
            text=f"{self.p2['owner']}: {self.p2['name']} ({self.p2['type']})",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=8,
        )
        p2_box.pack(side="right", expand=True, fill="both", padx=5)
        self.p2_hp_label = tk.Label(p2_box, font=("Arial", 11))
        self.p2_hp_label.pack()
        self.p2_bar = tk.Canvas(p2_box, width=180, height=16, bg="#ddd")
        self.p2_bar.pack(pady=4)

        self.turn_label = tk.Label(self.root, font=("Arial", 11, "bold"))
        self.turn_label.pack(pady=5)

        self.moves_frame = tk.Frame(self.root)
        self.moves_frame.pack(pady=5)
        self.move_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.moves_frame,
                width=24,
                height=2,
                command=lambda idx=i: self.handle_move_click(idx),
            )
            btn.grid(row=i // 2, column=i % 2, padx=6, pady=4)
            self.move_buttons.append(btn)

        self.log_text = tk.Text(
            self.root, height=9, width=60, state="disabled", font=("Arial", 10)
        )
        self.log_text.pack(pady=10, padx=20)

        tk.Button(
            self.root, text="Restart / Change Pokemon", command=self.show_setup_screen
        ).pack(pady=4)

        self.log(
            f"Battle started! {self.p1['name']} vs {self.p2['name']}!"
        )
        self.update_ui()

    def log(self, message):
        self.log_text.config(state="normal")
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def draw_hp_bar(self, canvas, hp, max_hp):
        canvas.delete("all")
        ratio = hp / max_hp
        color = "#2ecc71" if ratio > 0.5 else "#f1c40f" if ratio > 0.2 else "#e74c3c"
        canvas.create_rectangle(0, 0, int(180 * ratio), 16, fill=color, width=0)

    def update_ui(self):
        self.p1_hp_label.config(text=f"HP: {self.p1['hp']} / {self.p1['max_hp']}")
        self.p2_hp_label.config(text=f"HP: {self.p2['hp']} / {self.p2['max_hp']}")
        self.draw_hp_bar(self.p1_bar, self.p1["hp"], self.p1["max_hp"])
        self.draw_hp_bar(self.p2_bar, self.p2["hp"], self.p2["max_hp"])

        current = self.p1 if self.active_player == 1 else self.p2
        self.turn_label.config(
            text=f"Turn {self.turn} - {current['owner']}'s Move ({current['name']})"
        )

        move_items = list(current["moves"].items())
        for i, btn in enumerate(self.move_buttons):
            move_name, (m_type, power) = move_items[i]
            btn.config(text=f"{move_name}\n({m_type} | Power: {power})", state="normal")

    def execute_attack(self, attacker, defender, move_name):
        move_type, base_power = attacker["moves"][move_name]
        multiplier = TYPE_CHART.get((move_type, defender["type"]), 1.0)
        stab = 1.5 if move_type == attacker["type"] else 1.0
        damage = int(base_power * multiplier * stab)
        defender["hp"] = max(0, defender["hp"] - damage)

        self.log(f"{attacker['name']} used {move_name}!")
        if multiplier > 1.0:
            self.log("It's super effective!")
        elif multiplier < 1.0:
            self.log("It's not very effective...")
        self.log(f"Dealt {damage} damage to {defender['name']}!")

    def check_winner(self):
        if self.p2["hp"] == 0 or self.p1["hp"] == 0:
            self.update_ui()
            for btn in self.move_buttons:
                btn.config(state="disabled")
            winner = self.p1 if self.p2["hp"] == 0 else self.p2
            loser = self.p2 if self.p2["hp"] == 0 else self.p1
            self.log(f"\n{loser['name']} fainted! {winner['owner']} wins!")
            messagebox.showinfo(
                "Battle Over", f"{loser['name']} fainted!\n{winner['owner']} wins!"
            )
            return True
        return False

    def handle_move_click(self, move_idx):
        if self.active_player == 1:
            move_name = list(self.p1["moves"].keys())[move_idx]
            self.execute_attack(self.p1, self.p2, move_name)
            if self.check_winner():
                return

            if self.is_multiplayer:
                self.active_player = 2
                self.update_ui()
            else:
                cpu_move = random.choice(list(self.p2["moves"].keys()))
                self.execute_attack(self.p2, self.p1, cpu_move)
                self.log(
                    f"--- End of Turn {self.turn} | {self.p1['name']}: {self.p1['hp']} HP | {self.p2['name']}: {self.p2['hp']} HP ---"
                )
                if self.check_winner():
                    return
                self.turn += 1
                self.update_ui()
        else:
            move_name = list(self.p2["moves"].keys())[move_idx]
            self.execute_attack(self.p2, self.p1, move_name)
            self.log(
                f"--- End of Turn {self.turn} | {self.p1['name']}: {self.p1['hp']} HP | {self.p2['name']}: {self.p2['hp']} HP ---"
            )
            if self.check_winner():
                return
            self.active_player = 1
            self.turn += 1
            self.update_ui()


if __name__ == "__main__":
    root = tk.Tk()
    app = PokemonBattleGUI(root)
    root.mainloop()

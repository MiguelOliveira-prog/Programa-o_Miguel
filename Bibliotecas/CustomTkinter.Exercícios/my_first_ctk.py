import customtkinter as ctk
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Player:
    def __init__(self):
        self.max_hp = 100
        self.hp = 100
        self.damage = 10
        self.level = 1
        self.xp = 0

    def gain_xp(self, amount):
        self.xp += amount

        if self.xp >= self.level * 100:
            self.xp = 0
            self.level += 1
            self.max_hp += 20
            self.hp = self.max_hp
            self.damage += 5
            return True

        return False


class Enemy:
    def __init__(self, level):
        self.name = random.choice(
            [
                "Goblin",
                "Orc",
                "Esqueleto",
                "Slime",
                "Demônio"
            ]
        )

        self.hp = random.randint(
            30 + level * 5,
            60 + level * 10
        )

        self.damage = random.randint(
            5 + level,
            10 + level * 2
        )


class RPGGame(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("⚔️ RPG Clicker")
        self.geometry("900x600")

        self.player = Player()
        self.enemy = Enemy(self.player.level)

        self.create_widgets()
        self.update_ui()

    def create_widgets(self):

        self.title_label = ctk.CTkLabel(
            self,
            text="⚔️ RPG CLICKER",
            font=("Segoe UI", 32, "bold")
        )
        self.title_label.pack(pady=20)

        self.stats_label = ctk.CTkLabel(
            self,
            text="",
            font=("Consolas", 18)
        )
        self.stats_label.pack()

        self.enemy_label = ctk.CTkLabel(
            self,
            text="",
            font=("Segoe UI", 24)
        )
        self.enemy_label.pack(pady=20)

        self.enemy_bar = ctk.CTkProgressBar(
            self,
            width=400
        )
        self.enemy_bar.pack()

        self.attack_button = ctk.CTkButton(
            self,
            text="⚔️ Atacar",
            height=60,
            font=("Segoe UI", 20),
            command=self.attack
        )
        self.attack_button.pack(pady=20)

        self.log = ctk.CTkTextbox(
            self,
            width=700,
            height=250
        )
        self.log.pack(pady=20)

    def add_log(self, text):
        self.log.insert("end", text + "\n")
        self.log.see("end")

    def update_ui(self):

        self.stats_label.configure(
            text=(
                f"HP: {self.player.hp}/{self.player.max_hp} | "
                f"LVL: {self.player.level} | "
                f"XP: {self.player.xp}"
            )
        )

        self.enemy_label.configure(
            text=f"{self.enemy.name} ({self.enemy.hp} HP)"
        )

        max_hp = 60 + self.player.level * 10

        self.enemy_bar.set(
            max(0, self.enemy.hp) / max_hp
        )

    def attack(self):

        damage = random.randint(
            self.player.damage - 3,
            self.player.damage + 5
        )

        self.enemy.hp -= damage

        self.add_log(
            f"Você causou {damage} de dano."
        )

        if self.enemy.hp <= 0:

            xp = random.randint(20, 50)

            self.add_log(
                f"{self.enemy.name} derrotado!"
            )

            self.add_log(
                f"+{xp} XP"
            )

            level_up = self.player.gain_xp(xp)

            if level_up:
                self.add_log(
                    f"⭐ LEVEL UP! Agora nível {self.player.level}"
                )

            self.enemy = Enemy(self.player.level)

        else:

            enemy_damage = random.randint(
                1,
                self.enemy.damage
            )

            self.player.hp -= enemy_damage

            self.add_log(
                f"{self.enemy.name} atacou e causou {enemy_damage}."
            )

            if self.player.hp <= 0:

                self.attack_button.configure(
                    state="disabled"
                )

                self.add_log(
                    "☠️ GAME OVER"
                )

        self.update_ui()


if __name__ == "__main__":
    app = RPGGame()
    app.mainloop()
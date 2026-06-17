from abc import ABC, abstractmethod

class Champion(ABC):

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name

        # Edge Case: HP hoặc ATK <= 0
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage()

    def __add__(self, other):

        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus

class Mage(Champion):

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

champion_pool = [
    Warrior(
        "WAR01",
        "Rikkei Knight",
        1200,
        300,
        150
    ),
    Warrior(
        "WAR02",
        "Steel Guardian",
        1500,
        250,
        200
    ),
    Mage(
        "MAG01",
        "Rikkei Wizard",
        800,
        500,
        2
    )
]

def find_champion(champion_id):

    for champ in champion_pool:
        if champ.champion_id == champion_id:
            return champ

    return None

def show_champions():

    print("\n--- DANH SÁCH QUÂN CỜ ---")

    print(
        f"{'Mã':<8}"
        f"{'Tên':<20}"
        f"{'Hệ':<10}"
        f"{'HP':<8}"
        f"{'ATK':<8}"
        f"{'Chỉ số riêng':<20}"
        f"{'Chiến lực':<10}"
    )

    print("-" * 90)

    for champ in champion_pool:

        if isinstance(champ, Warrior):
            role = "Warrior"
            stat = f"Armor: {champ.shield_bonus}"

        else:
            role = "Mage"
            stat = f"AP: {champ.ability_power}"

        print(
            f"{champ.champion_id:<8}"
            f"{champ.name:<20}"
            f"{role:<10}"
            f"{champ.base_hp:<8}"
            f"{champ.base_atk:<8}"
            f"{stat:<20}"
            f"{champ.get_combat_power():<10.0f}"
        )

def add_champion():

    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")

    champion_id = input("Nhập mã tướng: ")

    # Edge Case: Trùng mã
    if find_champion(champion_id):
        print("Lỗi: Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    hp = int(input("Nhập HP: "))
    atk = int(input("Nhập ATK: "))

    if choice == "1":

        armor = int(input("Nhập Armor: "))

        champion = Warrior(
            champion_id,
            name,
            hp,
            atk,
            armor
        )

    elif choice == "2":

        ap = float(input("Nhập Ability Power: "))

        champion = Mage(
            champion_id,
            name,
            hp,
            atk,
            ap
        )

    else:
        print("Lựa chọn không hợp lệ!")
        return

    champion_pool.append(champion)

    print("Thêm tướng thành công!")
    print(
        f"Mã: {champion.champion_id} | "
        f"Tên: {champion.name} | "
        f"Chiến lực: {champion.get_combat_power():.0f}"
    )

def compare_champions():

    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    champ1 = find_champion(id1)
    champ2 = find_champion(id2)

    if not champ1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not champ2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print(
        f"{champ1.champion_id} - {champ1.name}"
        f" | Chiến lực: {champ1.get_combat_power():.0f}"
    )

    print(
        f"{champ2.champion_id} - {champ2.name}"
        f" | Chiến lực: {champ2.get_combat_power():.0f}"
    )

    if champ1 > champ2:
        print(
            f"{champ1.champion_id} - {champ1.name}"
            " mạnh hơn!"
        )
    else:
        print(
            f"{champ2.champion_id} - {champ2.name}"
            " mạnh hơn!"
        )

def team_power():

    ids = input(
        "Nhập danh sách mã (cách nhau bằng dấu phẩy): "
    )

    ids = ids.split(",")

    total = 0

    print("\nDanh sách đội hình:")

    for code in ids:

        code = code.strip()

        champ = find_champion(code)

        if not champ:
            print(
                f"Mã tướng {code} "
                "không hợp lệ, bỏ qua!"
            )
            continue

        print(
            f"{champ.champion_id} - "
            f"{champ.name} | "
            f"Chiến lực: "
            f"{champ.get_combat_power():.0f}"
        )

        total += champ

    print(f"\nTổng chiến lực đội hình: {total:.0f}")

while True:

    print("\n===== RIKKEI RPG =====")
    print("1. Hiển thị bể tướng")
    print("2. Thêm quân cờ")
    print("3. So sánh 2 quân cờ")
    print("4. Tính tổng chiến lực đội hình")
    print("5. Thoát")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        show_champions()

    elif choice == "2":
        add_champion()

    elif choice == "3":
        compare_champions()

    elif choice == "4":
        team_power()

    elif choice == "5":
        print(
            "Cảm ơn bạn đã sử dụng "
            "Rikkei RPG - Auto-Battler Manager!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ!")
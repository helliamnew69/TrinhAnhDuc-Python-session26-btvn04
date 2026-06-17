from abc import ABC, abstractmethod


# =========================
# ABSTRACT CLASS
# =========================

class Equipment(ABC):

    @abstractmethod
    def calculate_total_damage(self):
        pass


# =========================
# WEAPON
# =========================

class Weapon(Equipment):

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level=0
    ):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return (
            self.base_damage
            + self.upgrade_level * 10
        )

    def __gt__(self, other):

        if not isinstance(
            other,
            Equipment
        ):
            print(
                "Chỉ có thể so sánh "
                "giữa các trang bị!"
            )
            return False

        return (
            self.calculate_total_damage()
            >
            other.calculate_total_damage()
        )

    def __add__(self, other):

        if not isinstance(
            other,
            Equipment
        ):
            print(
                "Chỉ có thể dung hợp "
                "giữa các trang bị!"
            )
            return NotImplemented

        new_name = (
            f"Fusion("
            f"{self.name} + "
            f"{other.name})"
        )

        new_base_damage = (
            self.base_damage
            + other.base_damage
        )

        new_upgrade_level = (
            self.upgrade_level
            + other.upgrade_level
        )

        return Weapon(
            new_name,
            new_base_damage,
            new_upgrade_level
        )


# =========================
# MIXIN
# =========================

class MagicMixin:

    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(
            f"{self.name} "
            f"đang phát sáng!"
        )


# =========================
# MAGIC SWORD
# =========================

class MagicSword(
    Weapon,
    MagicMixin
):

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level,
        magic_power
    ):

        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):

        return (
            self.base_damage
            + self.upgrade_level * 10
            + self.magic_power
        )


# =========================
# HELPER FUNCTIONS
# =========================

def input_positive_int(message):

    try:
        value = int(input(message))

        if value <= 0:
            print(
                "Giá trị phải lớn hơn 0!"
            )
            return None

        return value

    except ValueError:
        print(
            "Vui lòng nhập số!"
        )
        return None


def display_inventory(inventory):

    print(
        "\n--- KHO VŨ KHÍ "
        "CỦA NGƯỜI CHƠI ---"
    )

    if not inventory:

        print(
            "Kho vũ khí hiện đang trống."
        )

        print(
            "Vui lòng rèn vũ khí bằng "
            "Chức năng 2 hoặc "
            "Chức năng 3."
        )

        return

    print(
        "STT | Tên vũ khí | "
        "Loại | Cấp | "
        "Sát thương tổng"
    )

    print("-" * 70)

    for index, item in enumerate(
        inventory,
        start=1
    ):

        print(
            f"{index:<4}| "
            f"{item.name:<25}| "
            f"{type(item).__name__:<12}| "
            f"{item.upgrade_level:<5}| "
            f"{item.calculate_total_damage()}"
        )


def forge_weapon(inventory):

    print(
        "\n--- RÈN VŨ KHÍ "
        "VẬT LÝ ---"
    )

    name = input(
        "Nhập tên vũ khí: "
    )

    base_damage = input_positive_int(
        "Nhập sát thương gốc: "
    )

    if base_damage is None:
        return

    upgrade_level = input_positive_int(
        "Nhập cấp cường hóa: "
    )

    if upgrade_level is None:
        return

    weapon = Weapon(
        name,
        base_damage,
        upgrade_level
    )

    inventory.append(weapon)

    print(
        "\n>> Rèn vũ khí vật lý "
        "thành công!"
    )

    print(
        f"Tên vũ khí: "
        f"{weapon.name}"
    )

    print("Loại: Weapon")

    print(
        f"Cấp cường hóa: "
        f"{weapon.upgrade_level}"
    )

    print(
        f"Sát thương tổng: "
        f"{weapon.calculate_total_damage()}"
    )


def forge_magic_sword(
    inventory
):

    print(
        "\n--- RÈN KIẾM "
        "MA THUẬT ---"
    )

    name = input(
        "Nhập tên kiếm ma thuật: "
    )

    base_damage = input_positive_int(
        "Nhập sát thương gốc: "
    )

    if base_damage is None:
        return

    upgrade_level = input_positive_int(
        "Nhập cấp cường hóa: "
    )

    if upgrade_level is None:
        return

    magic_power = input_positive_int(
        "Nhập sức mạnh "
        "phép thuật: "
    )

    if magic_power is None:
        return

    sword = MagicSword(
        name,
        base_damage,
        upgrade_level,
        magic_power
    )

    inventory.append(sword)

    print(
        "\n>> Rèn kiếm ma thuật "
        "thành công!"
    )

    print(
        f"Tên vũ khí: "
        f"{sword.name}"
    )

    print(
        "Loại: MagicSword"
    )

    print(
        f"Cấp cường hóa: "
        f"{sword.upgrade_level}"
    )

    print(
        f"Sát thương gốc: "
        f"{sword.base_damage}"
    )

    print(
        f"Sức mạnh phép thuật: "
        f"{sword.magic_power}"
    )

    print(
        f"Sát thương tổng: "
        f"{sword.calculate_total_damage()}"
    )


def evaluate_weapon(
    inventory
):

    print(
        "\n--- THẨM ĐỊNH "
        "VŨ KHÍ ---"
    )

    if len(inventory) < 2:

        print(
            "Cần ít nhất 2 vũ khí "
            "trong kho để "
            "thẩm định!"
        )

        return

    weapon_1 = inventory[0]
    weapon_2 = inventory[1]

    damage_1 = (
        weapon_1
        .calculate_total_damage()
    )

    damage_2 = (
        weapon_2
        .calculate_total_damage()
    )

    print(
        "Vũ khí thứ nhất:"
    )

    print(
        f"{weapon_1.name} | "
        f"Loại: "
        f"{type(weapon_1).__name__} | "
        f"Sát thương: "
        f"{damage_1}"
    )

    print()

    print(
        "Vũ khí thứ hai:"
    )

    print(
        f"{weapon_2.name} | "
        f"Loại: "
        f"{type(weapon_2).__name__} | "
        f"Sát thương: "
        f"{damage_2}"
    )

    print()

    if damage_1 == damage_2:

        print(
            "Kết quả: "
            "Hai vũ khí có "
            "sức mạnh ngang nhau."
        )

    elif weapon_1 > weapon_2:

        print(
            f"Kết quả: "
            f"{weapon_1.name} "
            f"mạnh hơn "
            f"{weapon_2.name}."
        )

    else:

        print(
            f"Kết quả: "
            f"{weapon_2.name} "
            f"mạnh hơn "
            f"{weapon_1.name}."
        )


def fuse_weapon(
    inventory
):

    print(
        "\n--- DUNG HỢP "
        "VŨ KHÍ ---"
    )

    if len(inventory) < 2:

        print(
            "Cần ít nhất 2 vũ khí "
            "trong kho để "
            "dung hợp!"
        )

        return

    weapon_1 = inventory[0]
    weapon_2 = inventory[1]

    print(
        "Đang dung hợp "
        "2 vũ khí đầu tiên "
        "trong kho..."
    )

    print()

    print(
        f"Vũ khí 1: "
        f"{weapon_1.name} | "
        f"Cấp: "
        f"{weapon_1.upgrade_level} | "
        f"Sát thương: "
        f"{weapon_1.calculate_total_damage()}"
    )

    print()

    print(
        f"Vũ khí 2: "
        f"{weapon_2.name} | "
        f"Cấp: "
        f"{weapon_2.upgrade_level} | "
        f"Sát thương gốc: "
        f"{weapon_2.base_damage}"
    )

    new_weapon = (
        weapon_1 + weapon_2
    )

    inventory.pop(0)
    inventory.pop(0)

    inventory.append(
        new_weapon
    )

    print(
        "\n>> Dung hợp vũ khí "
        "thành công!"
    )

    print(
        f"Đã xóa khỏi kho: "
        f"{weapon_1.name}"
    )

    print(
        f"Đã xóa khỏi kho: "
        f"{weapon_2.name}"
    )

    print()

    print(
        f"Vũ khí mới: "
        f"{new_weapon.name}"
    )

    print("Loại: Weapon")

    print(
        f"Cấp cường hóa: "
        f"{new_weapon.upgrade_level}"
    )

    print(
        f"Sát thương tổng: "
        f"{new_weapon.calculate_total_damage()}"
    )


# =========================
# MAIN PROGRAM
# =========================

inventory = []

while True:

    print(
        "\n===== LÒ RÈN "
        "VŨ KHÍ RIKKEI STUDIOS ====="
    )

    print(
        "1. Xem kho vũ khí"
    )

    print(
        "2. Rèn Vũ khí Vật lý"
    )

    print(
        "3. Rèn Kiếm Ma Thuật"
    )

    print(
        "4. Thẩm định vũ khí"
    )

    print(
        "5. Dung hợp vũ khí"
    )

    print(
        "6. Thoát game"
    )

    try:

        choice = int(
            input(
                "\nChọn chức năng "
                "(1-6): "
            )
        )

        match choice:

            case 1:
                display_inventory(
                    inventory
                )

            case 2:
                forge_weapon(
                    inventory
                )

            case 3:
                forge_magic_sword(
                    inventory
                )

            case 4:
                evaluate_weapon(
                    inventory
                )

            case 5:
                fuse_weapon(
                    inventory
                )

            case 6:

                print(
                    "Thoát Lò Rèn. "
                    "Hẹn gặp lại "
                    "Anh hùng!"
                )

                break

            case _:

                print(
                    "Lựa chọn "
                    "không hợp lệ!"
                )

    except ValueError:

        print(
            "Vui lòng nhập "
            "một số từ 1-6!"
        )
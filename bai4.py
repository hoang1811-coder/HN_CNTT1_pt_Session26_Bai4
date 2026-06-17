import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from abc import ABC, abstractmethodw

class Equipment(ABC):
    @abstractmethodw
    def calculate_total_damage(self):
        pass

class Weapon(Equipment):
    # vk
    def __init__(self, name, base_damage, upgrade_level):
        self.name = name.strip().title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        # sát thương
        return self.base_damage + (self.upgrade_level * 10)
    
    def __gt__(self, other):
        if not isinstance(other, Weapon):
            print('Lỗi, hệ thống chỉ có thể so sánh giữa các trang bị')
            return False
        return self.calculate_total_damage() > other.calculate_total_damage()
    

    def __add__(self, other):
        # nạp côg
        if not isinstance(other, Weapon):
            print('Chỉ có thể dung hợp giữa các vũ khĩ với nhau!')
            return None
        
        fusion_name =  f"Fusion({self.name} + {other.name})"
        fusion_base_damage = self.base_damage + other.base_damage
        fusion_upgrade_level = self.upgrade_level + other.upgrade_level

        # trả về wea mới
        return Weapon(name=fusion_name, base_damage=fusion_base_damage, upgrade_level=fusion_upgrade_level)
    
class MagicMixin:
    # cl phép
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        return  f"Vũ khí tỏa ra luồng hào quang ma thuật mạnh: {self.magic_power} điểm"

class MagicSword(Weapon, MagicMixin):
    # kiếm kế thừa 2 thuộc tinh
    # định tuyến 2 thuộc ính
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        super().__init__(name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power
    
# main
def run_blacksmith_system():
    inventory: list[Equipment] = []

    while True:
        print("""===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================
                1. Xem kho vũ khí & Sát thương tổng
                2. Rèn Vũ khí Vật lý (Tạo Weapon)
                3. Rèn Kiếm Ma Thuật (Tạo MagicSword)
                4. Thẩm định vũ khí (So sánh lớn hơn)
                5. Dung hợp vũ khí (Cộng dồn cấp độ)
                6. Thoát game
                ====================================================== 
                Chọn chức năng (1-6):
            """)
        
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print("KHO VŨ KHÍ CỦA NGƯỜI CHƠI")
                if not inventory:
                    print("Kho vũ khí hiện đang trống")
                    continue
                    
                print(f"{'STT'} | {'Tên vũ khí'} | {'Loại'} | {'Cấp'} | Sát thương tổng")
                for index, item in enumerate(inventory, start=1):

                    total_dmg = item.calculate_total_damage()
                    item_type = item.__class__.__name__
                    print(f"{index} | {item.name} | {item_type} | {item.upgrade_level} | {total_dmg}")

            case "2":
                print("RÈN VŨ KHÍ VẬT LÝ")
                name = input("Nhập tên vũ khí: ").strip()
                if not name:
                    print("Tên vũ khí không được trống!")
                    continue
                
                try:
                    base_damage = float(input("Nhập sát thương gốc: ").strip())
                    upgrade_level = int(input("Nhập cấp cường hóa: ").strip())
                    
                    if base_damage <= 0 or upgrade_level <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                except ValueError:
                    print("Sát thương hoặc cấp độ phải nhập bằng số hợp lệ!")
                    continue

                new_weapon = Weapon(name, base_damage, upgrade_level)
                inventory.append(new_weapon)
                
                print("Rèn vũ khí vật lý thành công!")
                print(f"Tên vũ khí: {new_weapon.name}")
                print(f"Loại: Weapon | Cấp cường hóa: {new_weapon.upgrade_level}")
                print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")

            case "3":
                print("RÈN KIẾM MA THUẬT")
                name = input("Nhập tên kiếm ma thuật: ").strip()
                if not name:
                    print("Tên kiếm không được trống!")
                    continue

                try:
                    base_damage = float(input("Nhập sát thương gốc: ").strip())
                    upgrade_level = int(input("Nhập cấp cường hóa: ").strip())
                    magic_power = float(input("Nhập sức mạnh phép thuật: ").strip())
                    
                    if base_damage <= 0 or upgrade_level <= 0 or magic_power <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                except ValueError:
                    print("Vui lòng nhập đúng định dạng số!")
                    continue

                new_magic_sword = MagicSword(name, base_damage, upgrade_level, magic_power)
                inventory.append(new_magic_sword)
                
                print("Rèn kiếm ma thuật thành công!")
                print(f"Tên vũ khí: {new_magic_sword.name}")
                print(f"Loại: MagicSword | Cấp cường hóa: {new_magic_sword.upgrade_level}")
                print(f"Sát thương gốc: {new_magic_sword.base_damage} | Sức mạnh phép thuật: {new_magic_sword.magic_power}")
                print(new_magic_sword.cast_glow())
                print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage()}")

            case "4":
                print("THẨM ĐỊNH VŨ KHÍ")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                    continue
                
                wp1 = inventory[0]
                wp2 = inventory[1]
                
                print("Vũ khí thứ nhất:")
                print(f"{wp1.name} | Loại: {wp1.__class__.__name__} | Sát thương: {wp1.calculate_total_damage()}")
                print("Vũ khí thứ hai:")
                print(f"{wp2.name} | Loại: {wp2.__class__.__name__} | Sát thương: {wp2.calculate_total_damage()}")
                
                if wp1 > wp2:
                    print(f"Kết quả: {wp1.name} mạnh hơn {wp2.name}.")
                elif wp2 > wp1:
                    print(f"Kết quả: {wp2.name} mạnh hơn {wp1.name}.")
                else:
                    print("Kết quả: Hai vũ khí có sức mạnh ngang nhau")

            case "5":
                print("DUNG HỢP VŨ KHÍ")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                    continue
                    
                wp1 = inventory[0]
                wp2 = inventory[1]
                
                print(f"Vũ khí 1: {wp1.name} | Cấp: {wp1.upgrade_level} | Sát thương: {wp1.calculate_total_damage()}")
                print(f"Vũ khí 2: {wp2.name} | Cấp: {wp2.upgrade_level} | Sát thương: {wp2.calculate_total_damage()} (Sát thương gốc: {wp2.base_damage})")
                
                fused_weapon = wp1 + wp2
                
                if fused_weapon is not None:
                    inventory.pop(0)
                    inventory.pop(0)
                    
                    inventory.append(fused_weapon)
                    
                    print("Dung hợp vũ khí thành công!")
                    print(f"Đã xóa khỏi kho: {wp1.name}")
                    print(f"Đã xóa khỏi kho: {wp2.name}\n")
                    print(f"Vũ khí mới: {fused_weapon.name}")
                    print(f"Loại: {fused_weapon.__class__.__name__}")
                    print(f"Cập cường hóa: {fused_weapon.upgrade_level}")
                    print(f"Sát thương tổng: {fused_weapon.calculate_total_damage()}")

            case "6":
                print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
            case _ :
                print("Chức năng không hợp lệ, vui lòng nhập số từ 1 đến 6")

if __name__ == "__main__":
    run_blacksmith_system()
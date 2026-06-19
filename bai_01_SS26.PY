""" 
Phân tích lỗi:
    - Dòng print(f"Chiến binh {w1.name}...") lại văng lỗi AttributeError 
    vì lập trình viên không gọi super().__init__(...), các thuộc tính 
    name, hp, và attack_power chưa bao giờ được khởi tạo cho đối tượng w1.

    - Nếu không dùng super().__init__ thì có thể gọi trực tiếp tên lớp cha
    Character.__init__(self, name, hp, attack_power). -> Lưu ý: Không khuyến khích 
    sử dụng.

    - Lỗi (Exception): TypeError: '>' not supported between instances of 'Warrior' and 'Warrior'.
    - Dấu > chỉ hoạt động với các kiểu dữ liệu cơ bản (số, chuỗi...).

    - Để dấu > hoạt động và so sánh 2 chiến binh dựa trên hàm get_total_power(), bạn cần khai báo 
    thêm "Dunder method" (Magic method) __gt__(self, other) vào trong lớp Warrior
    - Hàm này nhận 2 tham số: self (đối tượng bên trái dấu >) và other (đối tượng bên phải dấu >).
"""

# Sửa code
# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Sửa lỗi 1: Sử dụng super() để kế thừa thuộc tính từ Character
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    # Sửa lỗi 2: Nạp chồng toán tử > bằng __gt__
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()

# --- KỊCH BẢN MATCHMAKING ---
w1 = Warrior("Arthur", 1000, 150, 50)  # Tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Tổng: 190

print(f"Chiến binh {w1.name} xuất trận!")

# Giờ đây toán tử > đã hoạt động nhờ __gt__
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")
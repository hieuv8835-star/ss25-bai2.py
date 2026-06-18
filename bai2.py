class NetflixAccount:
    """
    Netflix Account Manager - OOP Simulation
    """

    # ================= CLASS ATTRIBUTES =================
    platform_name = "Netflix"
    max_profiles = 5

    # ================= INIT =================
    def __init__(self, email):
        self.email = email
        self.__password = None
        self.__plan = "Basic"
        self.profiles = []

    # ================= STATIC METHOD =================
    @staticmethod
    def validate_email(email):
        """Check email contains '@' and '.'"""
        return "@" in email and "." in email

    # ================= CLASS METHOD =================
    @classmethod
    def update_max_profiles(cls, new_limit):
        """Update global profile limit for all accounts"""
        cls.max_profiles = new_limit

    # ================= PASSWORD PROPERTY =================
    @property
    def password(self):
        """Return masked password"""
        return "********"

    @password.setter
    def password(self, new_password):
        """Set password with validation"""
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    # ================= PLAN PROPERTY =================
    @property
    def plan(self):
        """Read-only plan"""
        return self.__plan

    # ================= INSTANCE METHODS =================
    def add_profile(self, profile_name):
        """Add new profile if not exceed limit"""
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print(f"Profile '{profile_name}' đã được thêm thành công")

    def upgrade_plan(self, new_plan):
        """Upgrade subscription plan"""
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói {new_plan}")

    def display_info(self):
        """Display account information"""
        print("\n--- NETFLIX ACCOUNT INFO ---")
        print(f"Platform: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")  # masked
        print(f"Plan: {self.__plan}")
        print(f"Profiles ({len(self.profiles)}): {self.profiles}")


# ================= MAIN SYSTEM =================
def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát")

        choice = input("Chọn chức năng (1-6): ")

        # ========== 1 ==========
        if choice == "1":
            print("\n--- REGISTER ---")

            email = input("Nhập email: ")

            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue

            account = NetflixAccount(email)

            while True:
                try:
                    pwd = input("Nhập mật khẩu: ")
                    account.password = pwd
                    break
                except ValueError as e:
                    print(e)

            current_account = account
            print("Đăng ký thành công!")
            current_account.display_info()

        # ========== 2 ==========
        elif choice == "2":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue
            current_account.display_info()

        # ========== 3 ==========
        elif choice == "3":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue

            profile_name = input("Nhập tên profile: ")
            current_account.add_profile(profile_name)

        # ========== 4 ==========
        elif choice == "4":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue

            print("Các gói: Basic | Standard | Premium")
            plan = input("Nhập gói muốn nâng cấp: ")

            current_account.upgrade_plan(plan)

        # ========== 5 ==========
        elif choice == "5":
            try:
                new_limit = int(input("Nhập số profile tối đa mới: "))
                NetflixAccount.update_max_profiles(new_limit)
                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")
            except ValueError:
                print("Giá trị không hợp lệ")

        # ========== 6 ==========
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
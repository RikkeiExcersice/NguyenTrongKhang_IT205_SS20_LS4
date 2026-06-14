import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

ACTIVE = "Active"
BENCHED = "Benched"


roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": ACTIVE
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": ACTIVE
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": BENCHED
    }
]


def calculate_actual_pay(player_dict):
    """
    Tính lương thực nhận.
    """

    salary = player_dict["salary"]
    status = player_dict["status"]

    if status == BENCHED:
        return salary * 0.5

    return salary


def find_player(roster_list, player_id):
    """
    Tìm tuyển thủ theo ID.
    """

    for player in roster_list:
        if player["player_id"] == player_id:
            return player

    return None


def display_roster(roster_list):
    """
    Hiển thị đội hình.
    """

    logging.info("Coach viewed the team roster.")

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(
        f"{'ID':<10} | {'Tên tuyển thủ':<20} | "
        f"{'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}"
    )

    print("-" * 80)

    for player in roster_list:

        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"

        name = player["name"]

        if status == BENCHED:
            name += " [DỰ BỊ]"

        print(
            f"{player['player_id']:<10} | "
            f"{name:<20} | "
            f"{player['role']:<15} | "
            f"{player['salary']:<12,.1f} | "
            f"{status}"
        )


def sign_player(roster_list):
    """
    Chiêu mộ tuyển thủ mới.
    """

    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    if find_player(roster_list, player_id):

        logging.warning(
            f"Failed to sign player - Duplicate player ID {player_id}"
        )

        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        return

    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()

    while True:

        try:
            salary = float(
                input("Nhập mức lương hàng tháng: ")
            )

            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue

            break

        except ValueError:

            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

            print("Lương phải là số. Vui lòng nhập lại.")

    player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": ACTIVE
    }

    roster_list.append(player)

    logging.info(
        f"Signed new player {name} with salary {salary}"
    )

    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")


def update_player_status(roster_list):
    """
    Cập nhật lương hoặc trạng thái.
    """

    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    player = find_player(roster_list, player_id)

    if not player:

        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )

        print(
            f"Không tìm thấy tuyển thủ mang mã {player_id}."
        )

        return

    print(f"\nTuyển thủ: {player['name']}")
    print(f"Vị trí: {player['role']}")
    print(f"Lương hiện tại: {player['salary']}")
    print(f"Trạng thái hiện tại: {player['status']}")

    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")

    choice = input(
        "Chọn chức năng cập nhật (1-2): "
    )

    if choice == "1":

        old_salary = player["salary"]

        while True:

            try:
                new_salary = float(
                    input("Nhập mức lương mới: ")
                )

                if new_salary <= 0:
                    print("Lương phải là số dương.")
                    continue

                break

            except ValueError:
                print("Lương phải là số.")

        player["salary"] = new_salary

        logging.info(
            f"Updated player {player_id} salary "
            f"from {old_salary} to {new_salary}"
        )

        print(
            f"Thành công: Đã cập nhật lương cho tuyển thủ "
            f"{player_id}."
        )

    elif choice == "2":

        print("\n1. Active")
        print("2. Benched")

        status_choice = input(
            "Nhập lựa chọn trạng thái (1-2): "
        )

        old_status = player["status"]

        if status_choice == "1":
            player["status"] = ACTIVE
        elif status_choice == "2":
            player["status"] = BENCHED
        else:
            print("Lựa chọn không hợp lệ.")
            return

        logging.info(
            f"Updated player {player_id} status "
            f"from {old_status} to {player['status']}"
        )

        print(
            f"Thành công: Đã cập nhật trạng thái cho tuyển thủ "
            f"{player_id}."
        )


def generate_payroll_report(roster_list):
    """
    Báo cáo quỹ lương.
    """

    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total_payroll = 0

    print(
        f"{'ID':<10} | {'Tên tuyển thủ':<15} | "
        f"{'Trạng thái':<10} | "
        f"{'Lương gốc':<12} | "
        f"{'Lương thực nhận'}"
    )

    print("-" * 80)

    try:

        for player in roster_list:

            actual_pay = calculate_actual_pay(player)

            total_payroll += actual_pay

            print(
                f"{player['player_id']:<10} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{player['salary']:<12,.1f} | "
                f"{actual_pay:<12,.1f}"
            )

    except KeyError as error:

        logging.error(
            f"Missing key while generating payroll report: {error}"
        )

        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        total_payroll = 0

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll}")

    logging.info(
        f"Generated monthly payroll report. Total: {total_payroll}"
    )


def main():
    """
    Hàm điều khiển chương trình.
    """

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":

            logging.info("System shutdown.")

            print("Đã thoát hệ thống.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
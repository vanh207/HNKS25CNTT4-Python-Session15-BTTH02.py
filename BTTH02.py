""" 
    TA CẦN ARGUMENT KHI TA MUỐN TRUYỀN MỘT THAM SỐ MÀ TA MUỐN 
    TÍNH TOÁN CÓ THỂ THỰC HIỆN NHIỀU LÂN
    VỚI GOLBAL VARIBLES TA CÓ THỂ TÍNH TOÁN KHI MUỐN CỘNG HOẶC TRỪ TRỰC TIẾP VÀO BIẾN GỐC
"""

# GLOBAL
atm_vault_balance = 50000000 
user_account_balance = 10000000
# HÀM 
""" 
    HÀM HIỆN SỐ DƯ TÀI KHOẢN
"""
def  display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(
        f"Tài khoản của bạn: {user_account_balance:,} VND \n"
        f"(DEBUG) Tiền mặt trong ATM {atm_vault_balance:,} VND"
    )
""" 
    HÀM ĐỂ NẠP TIỀN VÒA TÌA KHOẢN 
    ĐẦU VÀO: NHẬP SỐ TIỀN MUỐN NÁP
    ĐẦU RA: GIAO DỊCH THÀNH CÔNG
"""
def  deposit_money(amount):
    global user_account_balance
    global atm_vault_balance
    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công ! số dư thài khoản hiện tại: {user_account_balance:,} VND")
# HÀM IN VÀ PHÂN CHỨC NĂNG
""" 
    Hàm hiện menu
        + Đầu vào: không có
        + Đầu ra: để người dùng nhập menu cho người dùng
"""
def show_menu():
    return int(input(
        f"{"SMART ATM".center(60,"=")} \n"
        f"{"1. Xem số dư".ljust(60," ")} \n"
        f"{"2. Nạp tiền".ljust(60," ")} \n"
        f"{"3. Rút tiền".ljust(60," ")} \n"
        f"{"4. Thoát chương trình".ljust(60," ")} \n"
        f"{""*60} \n"
        f">> Chọn giao dịch (1-4): "
        ))
""" 
    HÀM ĐỂ CHECK SỐ TIỀN
    ĐẦU VÀO: SỐ TIỀN MUỐN RÚT
    ĐẦU RA TRẢ VỀ 1 TRONG 3 TRẠNG THÁI
"""    
def check_withdrawal_rules(amount):
    local_fee = 1100 
    global atm_vault_balance
    global user_account_balance
    result_fee= amount + local_fee
    if (result_fee > user_account_balance):
        return "INSUFFICIENT_FUNDS"
    elif (result_fee > atm_vault_balance):
        return "ATM_OUT_OF_CASH"
    return result_fee
""" 
    HÀM ĐỂ TRỪ TIỀN
"""
def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance
    global atm_vault_balance
    print(
        f"GIAO DỊCH ĐANG NGỦ TỪ TỪ...\n"
        f"PHÍ ĐỂ CHUYỂN TIỀN {total_deduction:,} VND\n"
        )
    user_account_balance -= (total_deduction + amount_to_dispense)
    atm_vault_balance -= (total_deduction + amount_to_dispense)
    print(f"BẠN ĐÃ RÚT THÀNH CÔNG {amount_to_dispense:,} VND")
    print(f"SÓ DƯ TẢI KHOẢN CÒN LẠI: {user_account_balance:,} VND")

""" 
    HÀM QUẢN LÝ MENU 
    ĐẦU VÀO: KHÔNG CÓ 
    ĐẦU RA: THÔNG BÁO TỪ CÁC CHỨC NĂNG
"""
def management_menu():
    while True:
        try:
            choose = show_menu()
        except:
            print("Lỗi vì lựa chọn không khớp kiểu dữ liệu !")
            continue 
        match choose:
            case 1:
                print()
                display_balances()
                print()
            case 2:
                print()
                while True:
                    try:
                        money_to_input = int(input("Vui lòng nhập số tiền mà muốn nạp: "))
                    except:
                        print("Số tiền không hợp lệ với dữ liệu nhập !")
                        continue 
                    if(money_to_input < 0):
                        print("Số tiền không được để âm !")
                        continue 
                    break
                deposit_money(money_to_input)
                print()
            case 3:
                print()
                while True:
                    try:
                        money_to_out = int(input("Vui lòng nhập số tiền mà muốn rút: "))
                    except:
                        print("Số tiền không hợp lệ với dữ liệu nhập !")
                        continue 
                    if(money_to_out < 0):
                        print("Số tiền không được để âm !")
                        continue 
                    if(money_to_out % 50000 != 0):
                        print("Số tiền phải là bội số của 50000 !")
                        continue 
                    break
                total_money = check_withdrawal_rules(money_to_out)
                if(total_money == "INSUFFICIENT_FUNDS"):
                    print("Tiền bạn không đủ để chuyển")
                elif (total_money == "ATM_OUT_OF_CASH"):
                    print("Ngân hàng hết tiền rồi :( ")
                else:
                    execute_withdrawal(1100, money_to_out)
                print()
            case 4:
                print()
                print("Cảm on vì đã sử dụng chương trình")
                print()
                break
            case _:
                print("Lựa chọn menu không hợp lệ !")
                
""" 
HÀM MAIN
    + ĐẦU VÀO : KHÔNG CÓ
    + ĐẦU RA: CHỈ CHẠY THEO HÀM
"""
def main():
    management_menu()
    
if(__name__ == "__main__"):
    main()
                    
            
    
    
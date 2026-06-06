processed_logs = []
raw_logs = [] 
def clean_raw_logs():
    global raw_logs
    print("\n--- Nạp Dữ Liệu Log ---")
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    if not raw_input.strip():
        print("Dữ liệu nhập vào trống.")
        return
    delete_table = str.maketrans('','','!@#$')
    cleaned_string = raw_input.translate(delete_table)
    raw_logs = [log.strip() for log in cleaned_string.split(';') if log.strip()]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống")

def filter_warning_logs():
    global raw_logs, processed_logs
    print("\n--- LỌC CẢNH BÁO ---")

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
    processed_logs = [
        log
        for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")


def mask_ip_addresses():

    global processed_logs
    print("\n--- MÃ HÓA IP ---")

    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []

    masked_report = []

    for log in processed_logs:
        words = log.split()
        new_words = []

        for word in words:
            if "." in word and re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", word):
                ip_parts = word.split(".")
                # Thay thế 2 cụm cuối bằng dấu *
                ip_parts[2] = "*"
                ip_parts[3] = "*"
                masked_ip = ".".join(ip_parts)
                new_words.append(masked_ip)
            else:
                new_words.append(word)
        masked_report.append(" ".join(new_words))

    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_report, 1):
        print(f"{idx}. {log}")

    return masked_report    
while True:
    choice = input('''
    ============= SECURITY LOG ANALYZER =============
    1. Nhập và làm sạch dữ liệu Log thô
    2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
    3. Mã hóa địa chỉ IP (Masking)
    4. Đóng hệ thống
    =================================================
    Chọn chức năng (1-4): ''')
    match choice:
        case'1':
            clean_raw_logs()
        case'2':
            filter_warning_logs()
        case'3':
            mask_ip_addresses()
        case'4':
            print('kết thúc, thoát chương trình')
            break
        case _:
            print("lựa chọn k hợp lệ vui lòng chọn lại")
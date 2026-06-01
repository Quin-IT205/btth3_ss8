while True:
    print("+==================================================================+");
    print("|            HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS       |");
    print("+==================================================================+");
    print("|  1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê                |");
    print("|  2. Chuẩn hóa mã đơn hàng                                        |");
    print("|  3. Ẩn số điện thoại khách hàng                                  |");
    print("|  4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng          |");
    print("|  5. Thoát chương trình                                           |");
    print("+==================================================================+");
    choice = input("> Mời bạn chọn chức năng (1-5): ");

    match choice:
        case "1":
            sender_name = input("Nhập tên người gửi: ");
            sender_phone = input("Nhập số điện thoại người gửi: ");
            pickup_address = input("Nhập địa chỉ lấy hàng: ");
            receiver_name = input("Nhập tên người nhận: ");
            receiver_phone = input("Nhập số điện thoại người nhận: ");
            delivery_address = input("Nhập địa chỉ giao hàng: ");
            delivery_notes = input("Nhập ghi chú giao hàng: ");

            total_words = delivery_notes.count(" ") + 1;
        
            print(f"\n==== THÔNG TIN ĐƠN HÀNG GRAB EXPRESS ====");
            print(f"Người gửi: {sender_name.strip().title()} ({sender_phone})");
            print(f"Địa chỉ lấy hàng: {pickup_address.strip()}");
            print(f"-----------------------------------------");
            print(f"Người nhận: {receiver_name.strip().title()} ({receiver_phone})");
            print(f"Địa chỉ giao hàng: {delivery_address.strip()}");
            print(f"-----------------------------------------");
            print(f"ghi chú: {delivery_notes.strip().lower()}");
            print(f"GHI CHÚ: {delivery_notes.strip().upper()}");
            print(f"Độ dài ghi chú: {len(delivery_notes)}");
            print(f"Số lượng từ trong ghi chú giao hàng: {total_words}");
            print(f"=========================================\n");
        
        case "2":
            order_code_raw = input("Nhập mã đơn hàng ban đầu: ");
            order_code_cleaned = order_code_raw.strip().upper().replace(" ", "-");

            if not order_code_cleaned.startswith("GRAB-"):
                order_code_cleaned = f"GRAB-{order_code_cleaned}"

            print("\n========================================");
            print("--- KẾT QUẢ CHUẨN HÓA MÃ ĐƠN HÀNG ---");
            print(f"Mã đơn hàng ban đầu: {order_code_raw}");
            print(f"Mã đơn hàng sau khi được chuẩn hóa: {order_code_cleaned}");
            print("========================================\n");

        case "3":
            sender_phone = input("Nhập số điện thoại người gửi: ");
            receiver_phone = input("Nhập số điện thoại người nhận: ");
            
            sender_phone = sender_phone.strip();
            receiver_phone = receiver_phone.strip();
            
            if sender_phone == "" or receiver_phone == "":
                print("Lỗi: Số điện thoại không được để rỗng!");
                
            elif not sender_phone.isdigit() or not receiver_phone.isdigit():
                print("Lỗi: Số điện thoại chỉ được chứa các ký tự số (0-9)!");
                
            elif len(sender_phone) != 10 or len(receiver_phone) != 10:
                print("Lỗi: Số điện thoại phải có độ dài đúng 10 ký tự!");

            else:
                start_sender = sender_phone[:3];
                finish_sender = sender_phone[-2:];
                star = "*" * 5;
                phone_masked_sender = f"{start_sender}{star}{finish_sender}";
            
                start_receiver = receiver_phone[:3];
                finish_receiver = receiver_phone[-2:];
                star = "*" * 5;
                phone_masked_receiver = f"{start_receiver}{star}{finish_receiver}";

                print("\n====================================");
                print("--- KẾT QUẢ CHUẨN HÓA SĐT ---");
                print(f"SĐT người gửi: {phone_masked_sender}");
                print(f"SĐT người nhận: {phone_masked_receiver}");
                print("====================================\n");

        case "4":
            delivery_notes = "Tai nghe bluetooth âm thanh tốt, pin lâu, âm thanh rõ ràng" #ex

            search_word = input("Nhập từ khóa cần tìm: ");
            replace_word = input("Nhập từ khóa thay thế: ");

            if search_word not in delivery_notes:
                print("Từ khóa không được tìm thấy!");
            else:
                word_count = delivery_notes.count(search_word);
                updated_notes = delivery_notes.replace(search_word, replace_word);
        
                print(f"\n========================================");
                print(f"--- KẾT QUẢ TÌM KIẾM & THAY THẾ ---");
                print(f"Ghi chú đơn hàng hiện tại: {delivery_notes}");
                print(f"Số lần xuất hiện của từ khóa '{search_word}': {word_count}");
                print(f"-----------------------------------------");
                print(f"Ghi chú đơn hàng sau khi thay thế:");
                print(f"{updated_notes}");
                print(f"========================================\n");

        case "5":
            print("Thoát chương trình");
            break;
        case _:
            print("Vui lòng nhập đúng lựa chọn");
available_seats = 50 
flight_revenue = 0.0 
BASE_PRICE = 2000.0 

# KT SỐ 
def validated_input(num):
    return num > 0

#Tính tiền
def sum_money(num_ticket, rank):
    global BASE_PRICE
    total = 0
    if rank == 1:
        temp = num_ticket * BASE_PRICE
        price_service = temp * 0.05
        total = (num_ticket * BASE_PRICE) * 1.05
    elif rank == 2:
        temp = num_ticket * (BASE_PRICE * 1.5)
        price_service = temp * 0.05
        total = (num_ticket * (BASE_PRICE * 1.5)) * 1.05
    return total, temp, price_service
#CHỨC NĂNG 1
def order_ticket():
    global available_seats
    global flight_revenue
    print("--- ĐẶT VÉ MÁY BAY ---")
    while True:
        try:
            num_ticket = int(input("Nhập số lượng vé: "))
            if validated_input(num_ticket):
                if num_ticket > available_seats:
                    print("Lỗi không đủ ghế trống")
                    break
                else:
                    while True:
                        try:
                            choose_rank_seat = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

                            if validated_input(choose_rank_seat) in ( 1, 2):
                                print("-> Xác nhận đặt chỗ:")
                                if choose_rank_seat == 1:
                                    print(f"Số lượng: {num_ticket} | Hạng: Economy")
                                else:
                                    print(f"Số lượng: {num_ticket} | Hạng: Business")
                                total, temp_price, price_service = sum_money(num_ticket, choose_rank_seat)
                                available_seats -= num_ticket
                                flight_revenue += total
                                print(f"Tạm tính: ${temp_price:.1f}")
                                print(f"Phí dịch vụ (5%): ${price_service:.1f}")
                                print(f"Tổng thanh toán: ${total:.1f}")
                                print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
                                return
                            else:
                                print("Vui lòng chọn 1 hoặc 2!")
                        except ValueError:
                            print("Nhập lựa chọn 1 hoặc 2")
                            
                        print("Vui lòng chọn 1 hoặc 2")
            print("Chỉ nhập số lượng lớn hơn 0")
        except ValueError:
            print("Vui lòng nhập số nguyên dương")
            
def cancell_ticket():
    global available_seats
    global flight_revenue
    global BASE_PRICE
    print("--- HỦY VÉ & HOÀN TIỀN ---")
    while True:
        try:
            num_ticket = int(input("Nhập số lượng vé muốn hủy: "))
            ticket = validated_input(num_ticket)
            if ticket:
                if ticket + available_seats > 50:
                    print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra")
                    break
                else:
                    available_seats += num_ticket
                    flight_revenue -= (BASE_PRICE * 0.8)
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: $1600.0 (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
                    break
            print("Chỉ nhập số nguyên dương")
        except ValueError:
            print("Nhập số nguyên dương")

def status_flight():
    global available_seats
    global flight_revenue
    global BASE_PRICE 
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {50 - available_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")
def main():
    while True:
        print(f"============= SKYBOOKING SYSTEM =============\n"
        f"Chuyến bay: VN2026 | Khởi hành: Hà Nội\n"
        f"1. Đặt vé máy bay\n"
        f"2. Hủy vé & Hoàn tiền\n"
        f"3. Xem tình trạng chuyến bay\n"
        f"4. Đóng hệ thống\n"
        f"=============================================\n")
        while True:
            try: 
                choice = int(input("Chọn chức năng (1-4): "))
                
                if 1 <= choice <= 4:
                    break
                
                print("Vui lòng chỉ nhập từ 1 - 4")    
            except ValueError:
                print("Vui lòng chỉ nhập từ 1 - 4")
        
        match choice:
            case 1:
                order_ticket()
            case 2:
                cancell_ticket()
            case 3:
                status_flight()
            case 4:
                print("Thoát chương trình")
                break
    
    
if __name__ == "__main__":
    main()
# Lí do chương trình lại in ra dòng chữ ZeroDivisionError: division by zero
# phép chia số 0 là không xác định --> python sinh ra ngoại lệ division by zero

# khi xóa showmaker khỏi danh sách, khi xử lí đến chovy --> chương trình báo lỗi: value error vì dữ liệu deaths của tuyển thủ chovy là ba
# --> hàm int(ba) thất bại vì không chuyển đổi thành số

# Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành:
# ds --> player_list
# x --> player_record
# n --> player_name
# k,d,a --> kill, death, assist

# lợi ích việc tách hàm tính kda riêng: tái sử dụng, có thể kiểm thử dễ hơn, dễ bảo trì

data = [
    ("Faker", "10", "2", "8"),      
    ("ShowMaker", "15", "0", "10"), 
    ("Chovy", "12", "ba", "5")      
]

def calculate_kda(kills, deaths, assists):
    k = int(kills)
    d = int(deaths)
    a = int(assists)

    if d == 0:
        raise ZeroDivisionError
        
    return (k + a) / d

def process_tournament_results(player_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_list:
        name, kills, deaths, assists = player_record
        
        try:
            kda_score = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda_score:.1f}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            
        except Exception as e:
            print(f"Tuyển thủ {name}: Lỗi hệ thống ({e})")
            
    print("--- HOÀN TẤT ---")

process_tournament_results(data)
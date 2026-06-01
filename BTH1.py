while True:
    print("hệ thống quản lí nội dung tiktok")
    print("1.Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khỏa")
    print("3.Kiểm tra tính hpwj lệ của hastag")
    print("4. tìm kiếm và thay thế từ khóa trong mô tả")
    print("5 . thoat")

    choice = input("Nhập lựa chọn của bạn ")
    match choice :
        case "1":
            account_name = input("Nhập vào tên tài khoản :")
            title = input("Nhập vào tiêu đề:")
            description = input("Nhập vào mô tả: ")
            list_hashtag = input("Nhập vào ds hashtag: ")

            print(f"Tên tài khoản: {account_name.strip()}")
            print(f"Tiêu đề : {title.title().strip()}")
            print(f"Mô tả : {description.strip()}")
            print(f"Độ dài mô tả video: {len(description)}")
            
            #hôm nay tôi vui" => ["Hôm","nay","tôi","vui"] dùng split()
            # Sửa lỗi đếm từ: dùng len(description.split()) để chính xác hơn
            count_words = len(description.split())
            
            #"Hôm nay tôi vui"+> Dùng để count để đếm số khoảng trắng trong chuỗi
            count_space = description.count(" ")
            print(f" Số lượng từ trong môt tả :{count_words}") # In ra số từ đã chuẩn hóa
            
            #Xóa dấu , khi hashtag chuẩn hóa 
            temp_list = list_hashtag.split(",")
            # Loại bỏ khoảng trắng thừa của từng hashtag trước khi nối để không bị lỗi dính chữ
            temp_list = [tag.strip() for tag in temp_list if tag.strip() != ""]
            new_list_hashtag = " ".join(temp_list)
            print(f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng : {new_list_hashtag.strip()}")
            
            # đếm số lượng hastag dạng splis\t 
            count_hagtag = list_hashtag.split(",")
            print(f" Số lượng hastag: {len(temp_list)}")
            
            print(f"Mô tả vided chuyển thành chữ thường {description.lower()}")
            print(f"Mô tả vided chuyển thành chữ HOA {description.upper()}") # Sửa chữ hiển thị thành chữ HOA
            
        case "2":
                print(f"Tên tài khoản ban đầu: {account_name}")
                print(f"Tên tài khoản được chuẩn hóa @{account_name.strip().lower()}")
        case "3":
            new_hashtag = input("Nhập vào hastag mới ")
            if(len(new_hashtag) == 0):
                print("không được rỗng !")
            elif( not new_hashtag.startswith("#")) :
                print("Phải bắt đầu bằng dấu #")
            elif(" " in new_hashtag):
                print("Không được chứa khoảng trắng")  
            elif(len(new_hashtag)< 2):
                print("hashtag không được bé hơn 2 kí tự")
            else :
                print("hashtag hợp lệ")
                list_hashtag = list_hashtag + new_hashtag
                print(f"danh sách hashtag mới {list_hashtag}")        
        case "4":
            find_word = input("Nhập vào từ khóa cần tìm :")
            replace_word = input("Nhập vào từ khóa cần thay thế")
            count_word = description.count(find_word.lower())
            if(find_word.lower() in description):
                description = description.replace(find_word,replace_word)
                print(f"mô tả sau khi thay thế:{description}")
            print(f"Số luowjgn từ tìm được là{count_words}")
        case "5":
            print("Thoát")  
            break
        case _:
            print("Lựa chọn không hợp lệ ")



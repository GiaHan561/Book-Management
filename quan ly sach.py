books = []

while True:
    print("HE THONG QUAN LY SACH")

    print("1. Them sach")
    print("2. Hien thi sach")
    print("3. Tim sach")
    print("4. Xoa sach")
    print("5. Thoat")
    choice = input("Vui long nhap lua chon: ")

    if choice == "1":
        book_id = input("Ma sach: ")
        name = input("Ten sach: ")
        author = input("Tac gia: ")
        price = input("Gia sach: ")

        book= {
            "id" : book_id,
            "name": name,
            "author" : author,
            "price" : price
        }

        books.append(book)
        print("Luu sach thanh cong!")

    elif choice == "2":
        print("==DANH SACH SACH==")
        for book in books:
            print("====================")
            print("Ma sach: ", book["id"])
            print("Ten sach: ", book["name"])
            print("Tac gia: ", book["author"])
            print("Gia sach: ", book["price"])

    elif choice=="3":
        bookid = input("Nhap ma sach can tim: ")
        status = False
        for book in books:
            if bookid == book["id"]:
                  print("Ma sach: ", book["id"])
                  print("Ten sach: ", book["name"])
                  print("Tac gia: ", book["author"])
                  print("Gia sach: ", book["price"])
                  status = True
                  break

        if status == False:
            print("Khong tim thay ma sach!")

    elif choice == "4":
        bookdeleted = input("Nhap vao ma sach muon xoa: ")
        status2 = False
        for book in books:
            if bookdeleted == book["id"]:
                books.remove(book)
                print("Xoa sach thanh cong!")
                status2 = True
                break

        if status == False:
            print("Khong tim thay ma sach!")
            
    elif choice =="5":
        break
branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] #(Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] #(True là Đạt chỉ tiêu, False là Không đạt)
option = 0

while option != 4:
    print('===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====')
    print('1. Hiển thị báo cáo doanh thu tổng hợp')
    print('2. Thống kê chi nhánh Cao nhất / Thấp nhất')
    print('3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)')
    print('4. Thoát chương trình')
    print('================================================\n')

    option = int(input('Nhập vào lựa chọn của bạn(1-4): '))

    match option:
        case 1:
            print()
            print('--- BÁO CÁO DOANH THU TỔNG HỢP ---')
            print(f'{'Tên cơ sở':<30} | {'Doanh thu':<15} | {'Trạng thái':<10}')
            print('-'*61)
            for i in range(len(branch_names)):
                print(f'{branch_names[i]:<30} | {daily_revenues[i]:<15} | {'Đạt' if target_achieved[i] else 'Không đạt':<10}')
            print('-'*61)
            print(f'Tổng doanh thu toàn vùng: {sum(daily_revenues):,} VND')
            print()
        case 2:
            print()
            max_revenues = max(daily_revenues)
            min_revenues = min(daily_revenues)

            max_branch = branch_names[daily_revenues.index(max_revenues)]
            min_branch = branch_names[daily_revenues.index(min_revenues)]

            print('--- THỐNG KÊ CƠ SỞ NỔI BẬT ---')
            print(f'Cơ sở có doanh thu CAO NHẤT: {max_branch} ({max_revenues} VND)')
            print(f'Cơ sở có doanh thu CAO NHẤT: {min_branch} ({min_revenues} VND)')
            print()
        case 3:
            print()
            failed_branches = []
            for i, target in enumerate(target_achieved):
                if not target:
                    failed_branches.append(branch_names[i])
            print('--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---')
            print(f'{failed_branches}')
            print()
        case 4:
            print('Đã thoát chương trình')
        case _:
            print('[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!')
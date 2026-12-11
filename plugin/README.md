# Plugin Space Setup — template theo mục người dùng chọn

Template cài đặt Space cho Muse. Không có mục mặc định, không mang dữ liệu, tên mục hay thương hiệu của chủ cũ.

## Cài đặt

1. Nền tảng đọc `manifest.json`, skill ở `../SKILL.md`, khung ở `../templates/FRAME.md`, luồng ở `../templates/SETUP.md`.
2. Hỏi người dùng đúng một câu: “Bạn muốn có những mục nào?”
3. Người dùng tự liệt kê, chọn gợi ý, hoặc dán danh sách/file/link tùy ý.
4. Muse đề xuất cấu trúc trong từng mục, chỉ hỏi lại chỗ thật sự mơ hồ.
5. Trình danh sách cuối để người dùng xác nhận: tên từng Space đúng chữ sẽ hiện, đầu mục, việc đã xếp. Chưa xác nhận thì chưa tạo Space nào.
6. Xác nhận xong mới tạo Space mang đúng tên đã xác nhận, dữ liệu theo `../templates/space-frame.json`, kiểm bằng `../scripts/check-template.py`.
7. Kiểm mắt và ấn thật desktop + điện thoại trước khi bàn giao.

## Luật khung không đổi

- Ấn việc hiện nội dung luôn, không thẻ; chỉ việc chứa việc con mới hiện thẻ con.
- Nội dung mô tả nằm ngay tại trang: là gì, gồm gì, đang làm, trạng thái thật, chưa xong, link trong nội dung.
- Không trang trung gian, không mục Liên quan đóng thẻ, không lẫn nội dung giữa các việc.
- Tài liệu dài có mục lục; PDF/slide/sách lật trang thật kèm số trang.
- Topbar chỉ ở trang trong; quay lại đúng vị trí.
- Có logo thật dùng logo làm preview, không thừa khoảng trắng quanh biểu tượng.
- Thương hiệu, màu, font, logo là của người dùng đang setup.

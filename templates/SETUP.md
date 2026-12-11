# Luồng setup Space từ template

Dùng khi người dùng mới cài skill/plugin, hoặc khi họ muốn thêm, đổi tên mục. Template không có mục mặc định và không mang dữ liệu của chủ cũ.

## Bước 1 — Hỏi các mục người dùng muốn có

Hỏi đúng một câu mở đầu:

> Bạn muốn có những mục nào?

Người dùng trả lời tự do: tự liệt kê mỗi dòng một mục, chọn từ gợi ý, dán danh sách/file/link sẵn có, hoặc nói bằng lời thường để Muse tự tách mục. Không ép định dạng, không hỏi dồn trước khi họ trả lời. Chỉ khi họ chưa biết muốn mục gì mới đưa gợi ý, và nói rõ đó chỉ là gợi ý, không phải mặc định.

## Bước 2 — Đề xuất cấu trúc

Từ câu trả lời, Muse đề xuất cho từng mục: đầu mục bên trong, việc/tài liệu thuộc đầu mục nào, việc nào chứa việc con, preview/logo thật nếu đã có. Chỉ hỏi lại chỗ thật sự mơ hồ hoặc cần người dùng quyết, một câu kèm phương án đề xuất.

## Bước 3 — Xác nhận danh sách cuối

Trình lại toàn bộ danh sách: tên từng Space sẽ hiện đúng chữ sẽ dùng, đầu mục trong từng Space, việc/tài liệu đã xếp, phần chưa có nội dung thật. Người dùng sửa, thêm, bớt, đổi thứ tự tùy ý.

Chưa được xác nhận thì chưa tạo Space nào. Khi người dùng xác nhận, ghi `setup.confirmed: true` và `setup.confirmed_names` đúng tên các Space vào dữ liệu, chạy `scripts/check-template.py` để kiểm trước khi dựng.

## Bước 4 — Tạo Space theo tên đã xác nhận

Mỗi mục đã xác nhận thành một Space mang đúng tên đó, slug là dạng không dấu của tên. Mọi Space dùng bộ khung `FRAME.md`, dữ liệu theo `space-frame.json`. Không tự thêm mục, đầu mục, thẻ hay nội dung người dùng không có; chưa có nội dung thật thì ghi rõ chưa có. Thương hiệu, màu, font, logo của người dùng; chưa có thì trung tính.

## Bước 5 — Kiểm trước khi bàn giao

Kiểm mắt và ấn thật desktop + điện thoại: trang đầu, từng đầu mục, ấn từng việc, trang sâu nhất, lật trang tài liệu, quay lại, tiến tới, về trang đầu. Tên Space đúng tên đã xác nhận. Chưa trọn thì ghi rõ.

## Bước 6 — Vận hành sau setup

Việc mới qua chat tự xếp vào đúng mục/đầu mục đã xác nhận, cập nhật thẻ trang đầu, kiểm live. Thêm mục mới hoặc đổi tên mục thì quay lại bước 1–3: hỏi, đề xuất, xác nhận danh sách cuối rồi mới tạo hay đổi.

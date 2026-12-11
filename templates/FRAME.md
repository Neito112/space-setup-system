# Template chung Space — bộ khung duy nhất

Mọi Space quản lí dùng đúng một bộ khung này, giống nhau hoàn toàn về cấu trúc và cách vận hành. Khác nhau chỉ ở dữ liệu: tên mảng, đầu mục, công việc, nội dung, preview/logo và biến thương hiệu. Sau này đóng gói thành plugin đem đi nơi khác: plugin mang theo khung + luồng setup, không mang dữ liệu của chủ cũ.

## Nguyên tắc khung
- Một Space = một mảng quản lí. Mở Space là trang đầu của mảng.
- Trang đầu: các đầu mục tách khối rõ, trong mỗi đầu mục là lưới thẻ ảnh/logo ít chữ, chỉ tên ngắn và một dòng trạng thái thật nếu có.
- Ấn thẻ công việc nào là hiện nội dung luôn, không có thẻ nào hết.
- Ngoại lệ duy nhất: nội dung của công việc đó chính là các công việc con khác thì hiện thẻ con.
- Không trang trung gian, không nút vào Space, không mục Liên quan đóng thành thẻ. Link thuộc đúng chủ nằm trong nội dung dạng link thường.
- Mỗi công việc chỉ chứa nội dung thuộc đúng nó. Không lẫn nội dung, link, số liệu của công việc khác.
- Nội dung dài chia tiêu đề, mục lục, đoạn rõ; không tường chữ dính nhau.
- PDF, slide, sách: next/back trang thật, số trang hiện tại/tổng, phím mũi tên và chạm đều dùng được.
- Trang trong có topbar điều hướng: quay lại, tiến tới, trang đầu, đường dẫn. Trang đầu không có thanh điều hướng thừa, không nút tạo mới.
- Quay lại về đúng vị trí cuộn và trạng thái trước đó. Lịch sử thật trong cùng Space, không móc link sang Space con riêng.
- Có logo thật thì dùng logo làm preview, không tự tạo ảnh preview thay logo.
- Desktop và điện thoại cùng một khung, không tràn ngang.

## Các loại trang trong khung
1. `main` — trang đầu mảng: đầu mục + lưới thẻ công việc.
2. `content` — nội dung một công việc hiện ngay tại trang: mô tả công việc là gì, gồm những gì, việc đang làm, trạng thái thật, phần còn chưa xong, link trong nội dung. Không thẻ, và không được chỉ có vài dòng giới thiệu rồi link — người mở phải đọc được nội dung mô tả của công việc ngay tại đây.
3. `children` — công việc mà nội dung là công việc con: tiêu đề, tóm tắt ngắn nếu cần, lưới thẻ con.
4. `document` — tài liệu dài: tiêu đề, tóm tắt, mục lục nhảy mục, thân chia mục, nguồn cuối bài.
5. `pager` — PDF/slide/sách: một trang một lúc, next/back, số trang, phím và chạm.
6. `app` — công việc là app thật: hiện app hoặc hồ sơ app trung thực, nói rõ phần nào chưa chạy thật, không giả lập thành đã chạy.

## Dữ liệu vào khung
Xem `space-frame.json`. Mỗi mục chỉ thuộc một trong hai dạng:
- `kind: "content" | "document" | "pager" | "app"` — có nội dung, không có thẻ con.
- `kind: "children"` — nội dung là các mục con, chỉ dạng này mới hiện thẻ bên trong.

## Biến thương hiệu
Màu, font, logo chủ sở hữu là biến cấu hình, không khóa cứng trong khung. Khung khóa cấu trúc, luồng ấn, điều hướng và kiểm chứng; thương hiệu thay theo người dùng plugin.

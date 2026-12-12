# Space Setup — template cài đặt Space theo mục người dùng chọn

Skill này là một **template**, không phải hệ Space có sẵn của một người cụ thể. Nó không mang tên mục, dữ liệu, thương hiệu hay cấu trúc của chủ cũ. Khi được cài hoặc dùng lần đầu, Muse hỏi người dùng họ muốn có những mục nào, xác nhận danh sách cuối với họ, rồi mới tạo Space mang đúng tên đã xác nhận.

## Nguyên tắc gốc

- Không có mục mặc định. Không tự tạo sẵn Công việc, Nghiên cứu, Giảng dạy hay bất kỳ mục nào khác nếu người dùng chưa chọn. Các tên đó chỉ được đưa ra như gợi ý khi người dùng muốn xem ví dụ.
- Tên Space là tên người dùng xác nhận ở bước cuối, giữ nguyên chữ, không tự đổi, không tự thêm tiền tố hay hậu tố.
- Chưa xác nhận danh sách cuối thì chưa tạo Space nào.
- Template khóa bộ khung và cách vận hành. Mục, đầu mục, nội dung, màu, font, logo là của người dùng đang setup.
- Dữ liệu của một người dùng không bao giờ đi theo template sang người dùng khác.

## Luồng cài đặt bắt buộc

### 1. Hỏi các mục người dùng muốn có

Ngay khi cài xong hoặc lần đầu dùng skill, hỏi đúng một câu mở đầu:

> Bạn muốn có những mục nào?

Người dùng trả lời tự do theo cách nào cũng được:

- tự liệt kê, mỗi dòng một mục;
- chọn từ gợi ý Muse đưa ra;
- dán danh sách, file hoặc link sẵn có;
- nói bằng lời thường, Muse tự tách thành các mục.

Không ép định dạng. Không hỏi dồn nhiều câu trước khi họ trả lời câu này. Nếu họ chưa biết muốn mục gì, mới đưa vài gợi ý để chọn, và nói rõ đó chỉ là gợi ý.

### 2. Làm rõ cấu trúc trong từng mục

Từ câu trả lời, Muse đề xuất cấu trúc cho từng mục: đầu mục bên trong, các việc/tài liệu thuộc đầu mục nào, việc nào chứa việc con. Chỉ hỏi lại chỗ thật sự mơ hồ hoặc chỗ chỉ người dùng mới quyết được, mỗi lần một câu kèm phương án đề xuất.

### 3. Xác nhận danh sách cuối

Trình lại toàn bộ danh sách để người dùng xác nhận trước khi tạo bất cứ thứ gì:

- tên từng Space sẽ hiện, đúng chữ sẽ dùng;
- đầu mục trong từng Space;
- việc/tài liệu đã xếp vào từng đầu mục;
- phần nào chưa có nội dung thật.

Người dùng sửa tên, thêm, bớt, đổi thứ tự bao nhiêu lần cũng được. Chỉ khi họ xác nhận danh sách cuối mới sang bước tạo. Danh sách đã xác nhận ghi vào dữ liệu setup (`setup.confirmed: true`, `setup.confirmed_names` chứa đúng tên các Space) và kiểm bằng `scripts/check-template.py` trước khi dựng.

### 4. Tạo Space theo tên đã xác nhận

- Mỗi mục đã xác nhận thành một Space mang đúng tên đó. Slug là dạng không dấu của tên.
- Mọi Space dùng đúng một bộ khung trong `templates/FRAME.md`, dữ liệu theo `templates/space-frame.json`.
- Không tự thêm mục, đầu mục, thẻ hay nội dung người dùng không có. Chỗ chưa có nội dung thật thì ghi rõ chưa có, không bịa.
- Thương hiệu, màu, font, logo lấy của người dùng; chưa có thì dùng giao diện trung tính, không mượn thương hiệu của chủ cũ.

### 5. Kiểm trước khi bàn giao

Kiểm bằng mắt và ấn thật desktop + điện thoại: trang đầu từng Space, từng đầu mục, ấn từng việc, trang sâu nhất, lật trang tài liệu, quay lại, tiến tới, về trang đầu. Tên Space hiện đúng tên đã xác nhận. Còn chưa trọn thì ghi rõ, không báo xong bằng log.

## Bộ khung mọi Space

- Mở Space là trang đầu của mục đó. Trang đầu chia đầu mục rõ, trong mỗi đầu mục là lưới thẻ ảnh/logo ít chữ, chỉ tên ngắn.
- Ấn việc nào là hiện nội dung luôn, không có thẻ nào hết. Ngoại lệ duy nhất: nội dung của việc đó chính là các việc con khác thì hiện thẻ con.
- Không trang trung gian, không nút vào Space, không mục Liên quan đóng thành thẻ. Link thuộc đúng chủ nằm trong nội dung dạng link thường.
- Mỗi việc chỉ chứa nội dung thuộc đúng nó, không lẫn nội dung, link, số liệu của việc khác.
- Nội dung việc nằm ngay tại trang: là gì, gồm những gì, việc đang làm, trạng thái thật, phần chưa xong, link trong nội dung. Không chỉ vài dòng giới thiệu rồi link.
- Nội dung dài chia tiêu đề, mục lục, đoạn rõ. PDF, slide, sách: next/back trang thật, số trang, phím mũi tên và chạm đều dùng được.
- Trang trong có topbar: quay lại, tiến tới, trang đầu, đường dẫn. Trang đầu không thanh điều hướng thừa, không nút tạo mới.
- Quay lại về đúng vị trí cuộn và trạng thái trước đó. Lịch sử thật trong cùng Space, không móc link sang Space con riêng; nội dung con là trang nội bộ trong Space chứa nó.
- Có logo thật thì dùng logo làm preview, không tự tạo ảnh preview thay logo. Preview không thừa khoảng trắng quanh biểu tượng, không cắt cụt, không méo.
- Desktop và điện thoại cùng một khung, không tràn ngang.
- Không tự đổi tên/chữ người dùng đã xác nhận.

Chi tiết khung và các loại trang: `templates/FRAME.md`. Luồng setup đầy đủ: `templates/SETUP.md`.

## Vận hành sau khi setup

- Việc, tài liệu mới đến qua chat: Muse tự nhận diện, xếp vào đúng mục và đầu mục trong danh sách đã xác nhận, cập nhật thẻ ở trang đầu, kiểm live. Người dùng không phải bấm tạo hay tự sắp xếp trong Space.
- Muốn thêm mục mới, đổi tên mục, hoặc cấu trúc không còn khớp: quay lại bước hỏi và xác nhận danh sách cuối trước khi tạo hay đổi tên Space.
- Trước khi làm, tra ghi nhớ/bộ não thứ hai của chính người dùng đó nếu có, đối chiếu bản live thật. Không dùng dữ liệu của người dùng khác.
- Sửa lỗi khung thì sửa trong template rồi áp cho mọi Space dựng từ template, không vá riêng từng Space để lỗi cùng loại sót nơi khác.

## Ví dụ minh họa

`plugin/examples/du-lieu-mau.json` chỉ là ví dụ để thấy dữ liệu vào khung trông thế nào. Tên mục trong ví dụ không phải mặc định và không được tạo cho người dùng mới nếu họ không chọn.

## Bộ não thứ hai: Space là mặt xem trực tiếp

Mỗi hệ Space dựng từ template này kèm một bộ não thứ hai: vault ghi chú markdown (Obsidian) là nơi đội ghi trạng thái duy nhất, Space là mặt xem trực tiếp đồng bộ từ vault để người dùng xem thay vì mở Obsidian.

- Khu xem bộ não thứ hai đặt trong một Space đã xác nhận (đầu mục mở thẳng, ít lớp nhất, không tạo Space riêng nếu không thật cần): mục lục ghi chú theo nhóm, tìm kiếm toàn văn, ấn ghi chú đọc toàn văn ngay trong Space, wikilink bấm đi được, quay lại đúng chỗ. Mở ghi chú thấy bảng tóm tắt trước, toàn văn ở dưới.
- Trang việc/dự án hiện khối bảng tóm tắt lấy từ ghi chú vault tương ứng: trạng thái hiện tại, việc đang làm, còn nợ/chờ quyết, quyết định gần nhất, lỗi đang mở, mốc gần nhất, kèm tên ghi chú nguồn và thời điểm cập nhật. Phần tóm tắt nào dùng bảng biểu được thì dùng bảng.
- Mọi việc mới qua chat và việc cũ đang vận hành đều hệ thống cấu trúc: một ghi chú chuẩn trong vault theo `templates/brain/mau-ghi-chu-du-an.md` + một trang tóm tắt trong Space; đội tự tạo khi phân loại, không nút tạo trong Space. File log/code đầy đủ phía sau trong thư mục dự án; log/code không hiển thị trong Space, chỉ ghi đường dẫn trong ghi chú vault. Người dùng chỉ xem bảng tóm tắt.
- Đồng bộ: `templates/brain/sync.py` + `mapping.json` (mẫu `mapping.example.json`, `viewer_space` là Space chứa khu xem bộ não thứ hai, `office.space` nếu có Văn phòng ảo) sinh payload đúng schema action của từng Space nhận để đẩy nguyên văn JSON không đổi trường tay (payload Văn phòng dùng `generatedAt`, không có `schema`; payload mảng dùng `schema` + `generated_at`). Quét secret theo dòng trước khi đẩy: dòng dính mật khẩu/token/khóa/OTP kèm giá trị bị chặn và ghi log, nhưng hash/commit ghi nhãn rõ ràng (`hash`/`sha`/`commit`/`commit GitHub` + chuỗi hex) là dấu vân tay nội dung/mã commit công khai nên qua; kiểm chứng bằng `templates/brain/test_sync_secret.py`. Chỉ đẩy khi nội dung đổi qua action lưu bản chụp của Space, chạy lịch định kỳ im lặng khi không đổi.
- Tool tra cứu cho đội: `templates/brain/brain.py` (`list`, `search <từ khóa>`, `get <tên việc>`, `status`, `--full` khi thật cần) ra đúng bảng tóm tắt, tiết kiệm thời gian và token; bước tra cứu đầu tiên của mọi việc là chạy tool này thay vì đọc cả vault.
- Template không mang ghi chú, tên việc hay dữ liệu của người dùng trước; vault và mapping của người cài mới bắt đầu trống theo cấu trúc của họ.

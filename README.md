# Space Setup System

Template cài đặt Space cho Muse. Khi cài, Muse hỏi người dùng: “Bạn muốn có những mục nào?” Người dùng tự liệt kê, chọn gợi ý, hoặc dán danh sách/file/link tùy ý. Muse đề xuất cấu trúc trong từng mục, trình danh sách cuối để người dùng xác nhận, rồi mới tạo Space mang đúng tên đã xác nhận.

Không có mục mặc định. Template không mang dữ liệu, tên mục hay thương hiệu của chủ cũ.

## Bắt đầu

- Skill: `SKILL.md`
- Luồng setup: `templates/SETUP.md`
- Bộ khung: `templates/FRAME.md`
- Schema dữ liệu: `templates/space-frame.json`
- Kiểm dữ liệu: `python3 scripts/check-template.py plugin/examples/du-lieu-mau.json`
- Plugin: `plugin/manifest.json`

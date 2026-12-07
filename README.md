# Sổ Tay Việt Nhật · MVP 1.0
Web tĩnh tiếng Việt, dành cho cộng đồng ở Nhật. Không cần Node/Python trên hosting, không đăng nhập, không có backend, không có quảng cáo hoặc link hoa hồng mặc định. Quy tắc đối chiếu ngày 04/12/2026.

## Mở thử
Trong thư mục giải nén, chạy:
```sh
python3 -m http.server 8000
```
Mở http://localhost:8000/. Không mở trực tiếp file HTML bằng file:// vì JS modules cần HTTP. Thử ví dụ ở mỗi trang hoặc xem mục test bên dưới.

## Triển khai GitHub Pages (bản công cụ cộng đồng chưa bật thương mại)
1. Tạo repository của bạn. Ví dụ nếu dùng project Pages, dạng địa chỉ sẽ là https://TEN-TAI-KHOAN.github.io/TEN-REPO. Không đưa số liệu người dùng, thông tin ngân hàng, khóa bí mật hoặc ID tài khoản quảng cáo chưa muốn công khai vào repo.
2. Tại thư mục dự án, tạo canonical, robots và sitemap bằng URL thật, không dùng URL ví dụ:
   ```sh
   SITE_URL='https://TEN-TAI-KHOAN.github.io/TEN-REPO' python3 build.py
   ```
   Sitemap chưa được tạo trong bản gốc vì chưa có URL thật. Lệnh sẽ tạo sitemap cho cả 9 trang và cập nhật canonical. Nếu chuyển domain, chạy lại.
3. Đẩy toàn bộ nội dung thư mục vào gốc repo (gồm .nojekyll). Settings → Pages → Deploy from a branch → main / (root). Mở trang sau khi deploy, chạy thử hai công cụ ở địa chỉ thực và mở sitemap. HTML đã build, không cần cài Python trên GitHub.
4. GSC: tạo URL-prefix property khớp URL thật, làm theo phương thức xác minh Google hiện (file HTML hoặc meta tag). **Nếu dùng meta tag** hãy thêm thẻ xác minh vào template head trong build.py để lần build sau không làm mất. Gửi URL sitemap.xml của repo và kiểm tra lập chỉ mục hai trang công cụ. Không thể xác minh hoặc gửi sitemap qua GSC khi chưa có URL thật.
5. GA4 tùy chọn: tạo web stream, chép Measurement ID G-… vào assets/config.js. Khối chọn đồng ý sẽ hiện. Tắt Enhanced Measurement không cần thiết trong web stream; kiểm tra DebugView/Network chỉ có page_view và calculator_complete với tool_name (không kèm giá trị form). Thử từ chối và làm mới trước khi công bố; nếu chưa sẵn sàng, giữ ID rỗng.
6. Với project Pages, robots.txt trong thư mục repo không thay cho robots.txt cấp hostname của Google. Gửi sitemap trực tiếp qua GSC; với tên miền riêng, đặt robots.txt tại gốc hostname.

## Kiểm thử trước phát hành
```sh
node --test tests/*.test.mjs
python3 tests/site_test.py
```
Có thể chạy thêm `node tests/browser.cjs` sau khi cài Playwright và trình duyệt Chromium cho máy kiểm thử.
Kōsei: 36 tháng, 300.000 ¥ → 990.000 ¥ trước thuế, giữ lại 202.158 ¥, nhận ban đầu 787.842 ¥.
Kokumin: 24 tháng → 215.040 ¥ trong kỳ hỗ trợ.
Giảm trừ 2026: mẹ 58 tuổi không có ngoại lệ, 379.999 ¥ → chưa đạt; 380.000 ¥ → có thể đạt nếu các điều kiện và chứng từ đều hợp lệ.

## Bảo trì và giới hạn
- Quy tắc trong assets/rules.mjs, nội dung HTML sinh từ build.py, kiểm thử trong tests/. Mỗi lần thêm kỳ/năm, đối chiếu JPS/NTA, cập nhật ngày rà soát trên trang phương pháp và mã, thêm test mốc trước/sau, rồi build lại. Không tự nhân bảng 2026 cho năm khác.
- Không công bố kết quả cá nhân hóa ngoài phạm vi: Nenkin không xác nhận điều kiện nhận; khoản giảm trừ không phải tiền hoàn, không ước tính 住民税. Không gắn nút affiliate với kết quả máy tính.
- Tài liệu SEO và kiếm tiền: xem KE-HOACH.md. Rà tư cách lưu trú, thuế, điều khoản hosting và chính sách từng chiến dịch trước khi bật doanh thu. Không suy ra nghĩa vụ pháp lý chỉ từ tài khoản ngân hàng Việt Nam.

## Vị trí affiliate
Trang kiểm tra giảm trừ dẫn người đọc đến hướng dẫn chứng từ gửi tiền. Cuối bài hướng dẫn có thể hiển thị mục giới thiệu dịch vụ, sau phần nội dung và nguồn chính thức.

- `affiliate.json` mặc định là `[]`, nên mục giới thiệu được ẩn.
- Mỗi mục dịch vụ có ba trường `name`, `description` và `url`. Dùng tên đối tác thật, mô tả tính năng đã xác minh và URL HTTPS của chiến dịch.
- Chạy lại `build.py` với cấu hình `SITE_URL` đang dùng. Kiểm tra nhãn PR, thông báo hoa hồng và đích đến của liên kết trước khi phát hành.

# Sổ Tay Việt Nhật: kế hoạch ra mắt và kiếm tiền
Ngày đối chiếu nguồn: 04/12/2026. Đây là kế hoạch vận hành, không phải tư vấn thuế, cư trú hoặc kết luận đủ điều kiện nhận tiền.

## Mở đầu bằng hai nhu cầu có câu trả lời rõ
- **Nenkin (脱退一時金):** công cụ ước tính cho người đang tìm hiểu trước khi rời Nhật. Hiện rõ dữ liệu cần lấy ở đâu, kết quả trước thuế và phạm vi không hỗ trợ. Không giật tít “lấy lại hết tiền đã đóng”.
- **Giảm trừ người thân (扶養控除):** sàng lọc theo năm thuế, điều kiện và bộ chứng từ. Giảm trừ thu nhập chịu thuế không đồng nghĩa số tiền hoàn thuế. Không quảng cáo “cứ chuyển 38 man là được giảm thuế”.
- **Vì sao chưa thêm hàng loạt công cụ:** mục tiêu tháng đầu là xem người đọc có dùng được hai công cụ và hiểu giới hạn, không phải tối đa số trang. Viết riêng từng bài giải thích có ví dụ, nguồn, kỳ áp dụng và ngày đối chiếu.

## Cụm từ khóa và đường dẫn
Các cụm sau là giả thuyết về ý định tìm kiếm, **chưa có số liệu volume hoặc cạnh tranh**. Xác nhận bằng dữ liệu truy vấn trong Search Console sau khi xuất bản.

| Trang | Ý định chính | Cụm ưu tiên và nội dung bổ trợ |
| --- | --- | --- |
| `/` | Tìm công cụ đáng tin bằng tiếng Việt | Công cụ Nenkin và thuế Nhật cho người Việt; dẫn thẳng đến hai công cụ |
| `/nenkin/` | Cần một con số có giải thích | tính Nenkin khi về nước; tính tiền Nenkin lần 1; 厚生年金, 国民年金; 1 ví dụ số cho từng loại |
| `/ho-so-nenkin/` | Chuẩn bị giấy tờ | hồ sơ lấy Nenkin; đơn Nenkin tiếng Việt; phân biệt trợ cấp một lần và phần thuế khấu trừ |
| `/giam-tru-nguoi-than/` | Kiểm tra có thuộc diện giảm trừ | giảm trừ người phụ thuộc ở Việt Nam; giảm thuế Nhật khi nuôi bố mẹ; 扶養控除 |
| `/gui-tien-nuoi-nguoi-than/` | Kiểm tra giấy tờ và ngưỡng | giấy chuyển tiền làm giảm thuế Nhật; khi nào áp dụng 38 man; chứng từ cho từng người |
| `/phuong-phap/` và `/quyen-rieng-tu/` | Xác minh độ tin cậy | nguồn, ngày rà soát, giới hạn, cách xử lý thông tin; không cần nhồi từ khóa |

Mỗi trang chỉ cần một mục tiêu, title tự nhiên, một H1, liên kết nội bộ theo bước kế tiếp và HTML tĩnh có thể đọc khi JavaScript tắt. Đừng tạo các trang trùng chỉ để đổi “nenkin” thành “nekin”. Không bịa chức danh người duyệt; thêm tên/người rà soát khi có thật. Chỉ thay năm trong title sau khi đã cập nhật quy tắc và kiểm thử lại.

## Trước khi gửi Google Search Console
1. Mở bản thử trên điện thoại. Làm ít nhất 6 ca thật đã ẩn danh: mỗi chế độ Nenkin, tháng sát ngưỡng, người thân dưới 16 tuổi, tuổi 30–69 và hai mức chuyển sát ngưỡng, một ca thiếu điều kiện/chứng từ. Kiểm tra cụ thể cách ghi “ước tính” và nguồn bên cạnh số.
2. Chọn địa chỉ chuẩn. GitHub Pages có thể dùng cho bản giới thiệu/công cụ phi thương mại trong phạm vi điều khoản. Với mục tiêu vận hành kiếm tiền, **đừng mặc định Pages chấp nhận mô hình**: điều khoản giới hạn dùng Pages để vận hành kinh doanh trực tuyến, thương mại điện tử, website chủ yếu hỗ trợ giao dịch hoặc SaaS thương mại. Kiểm tra cách triển khai trước khi gắn quảng cáo/link; nếu không rõ, dùng hạ tầng tĩnh phù hợp mục đích thương mại. Repo mã nguồn vẫn có thể ở GitHub. Ưu tiên tên miền mình kiểm soát trước khi kéo traffic mạnh để giảm phụ thuộc khi đổi host.
3. Chốt URL tuyệt đối trong canonical và `sitemap.xml`; giữ phần `/ten-repo/` nếu dùng GitHub Project Pages. Không để URL mẫu, URL thử hay mã GA4 giả. Kiểm tra chính xác URL mở được trên host thật.
4. Vào Search Console, xác minh URL-prefix bằng phương thức phù hợp (ví dụ tệp HTML ở đúng đường dẫn thuộc tính) hoặc Domain bằng DNS nếu sở hữu domain. Nộp sitemap; kiểm tra URL trang chủ và hai công cụ. Sitemap giúp Google khám phá, **không đảm bảo lập chỉ mục hay tăng hạng**.
5. Cấu hình GA4 sau khi có Measurement ID thật và thiết lập điều kiện bật phù hợp với đối tượng áp dụng. Xem DebugView; chỉ dùng sự kiện tổng hợp như hoàn tất phép tính theo trang. Không gửi giá trị nhập, kết quả cá nhân, email, mã Nenkin, tình trạng sức khỏe, thông tin người thân hoặc đưa chúng vào URL/UTM. Công cụ phải chạy bình thường khi người dùng không bật đo lường. Chính sách riêng tư phải phản ánh cấu hình thực tế.

## Kiếm tiền theo hai cổng kiểm tra
**Cổng 1: AccessTrade.** Khi đăng ký xong, xác minh bằng điều khoản của **từng chiến dịch**: có nhận Publisher ở Nhật không; người truy cập/khách hàng tại Nhật có đủ điều kiện không; website SEO và bài Facebook/Zalo có được phép không; được dùng tiếng Việt, deep link, ưu đãi, quảng cáo từ khóa thương hiệu hay không; điều kiện đối soát, hủy, KYC, chứng từ và tài khoản nhận tiền. Việc AccessTrade hướng dẫn chuyển khoản ngân hàng không chứng minh chiến dịch chấp nhận traffic Nhật. Chỉ chọn sản phẩm thật sự phục vụ nhu cầu liên quan và sau khi được duyệt. Không lập bảng “rẻ nhất” nếu chưa có dữ liệu phí, tỷ giá và thời điểm đủ so sánh. Lưu xác nhận doanh thu, khoản bị hủy, phí, chứng từ và tỷ giá quy đổi có căn cứ.

**Cổng 2: AdSense.** Nộp sau khi có nội dung gốc hữu ích, chính sách công khai, điều hướng và dữ liệu sử dụng đủ để đánh giá. Không có ngưỡng traffic tự đặt nào bảo đảm được duyệt. Đặt quảng cáo cách xa nút tính, bảng kết quả và nguồn công; không triển khai che kết quả. Không bật mẫu quảng cáo, placeholder thương mại hoặc file xác nhận giả trước khi có mã thật và đã kiểm tra chính sách.

**Ba nguyên tắc xuyên suốt.** (1) Kết quả và nguồn đầy đủ kể cả khi không bấm link. (2) Ghi rõ gần phần giới thiệu/quảng cáo: “Phần này có liên kết tiếp thị. Trang có thể nhận hoa hồng khi bạn sử dụng liên kết”; thêm `rel="sponsored"` trên link có trả hoa hồng. (3) Nhận tiền vào tài khoản tại Việt Nam không tự quyết định nghĩa vụ thuế hay quyền làm thêm/bắt đầu kinh doanh tại Nhật. Trước khi bật kiếm tiền, đối chiếu diện cư trú, phạm vi hoạt động, nơi phát sinh thu nhập và nghĩa vụ khai báo ở cả hai nước với cơ quan/chuyên gia phù hợp, không coi “chưa lập công ty” là miễn kiểm tra.

## 30 ngày đầu
- **Tuần 1:** tự kiểm định, xác minh host/thẻ đo lường, gửi sitemap, chia sẻ 1 bài sát nhu cầu ở nhóm cho phép. Mục tiêu nội bộ: 3 phản hồi cho mỗi công cụ, không cần thông tin nhận dạng.
- **Tuần 2:** sửa 3 điểm khiến người dùng điền sai; kiểm tra trang đã được Google khám phá chưa. Nếu chỉ có ít lượt hiển thị, không kết luận từ CTR.
- **Tuần 3–4:** đối chiếu theo trang đích: hiển thị, lượt nhấp, truy vấn trong Search Console; lượt dùng thành công và lỗi tổng hợp nếu GA4 đã bật. Thử một thay đổi mỗi lần, như đổi vị trí chú thích “lương chuẩn không phải lương thực nhận”. Ưu tiên bài giải thích đáp lại thắc mắc lặp lại.
- **Sau vòng đầu:** nếu chiến dịch đủ điều kiện, thử một vị trí affiliate ở cuối bài phù hợp, không đặt trên kết quả. Đo riêng click và giao dịch đã đối soát; đừng dùng click để dự báo thu nhập. Chỉ mở rộng sau khi xác minh nội dung, lưu lại nguồn và biết ai chịu trách nhiệm cập nhật. Chủ site nên tự rà lại khi luật có hiệu lực hoặc trước mùa quyết toán.

### Bản nháp để tự đăng (không tự gửi)
**Facebook:** Mình làm một công cụ tiếng Việt để mọi người tự ước tính tiền Nenkin khi rời Nhật và kiểm tra giấy tờ giảm trừ cho người thân ở Việt Nam. Công cụ có ghi năm áp dụng và nguồn chính thức, không cần đăng nhập hay nhập số Nenkin. Nếu có chỗ nào khó hiểu, mọi người góp ý giúp mình nhé. [link]
 
**Zalo:** Mình gửi mọi người bản thử công cụ tính Nenkin và kiểm tra giấy tờ giảm trừ người thân. Có nguồn Nhật để đối chiếu và không cần gửi thông tin cá nhân. [link]

## Nguồn vận hành
- [Điều khoản GitHub Pages](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features), [Giới hạn GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).
- [AccessTrade: quy trình Publisher và quy định traffic theo chiến dịch](https://help.accesstrade.vn/knowledgebase/quy-trinh-co-ban/), [đối soát và thanh toán](https://help.accesstrade.vn/knowledgebase/chinh-sach-doi-soat-va-thanh-toan/).
- [Google: yêu cầu AdSense](https://support.google.com/adsense/answer/9724?hl=en), [gắn thuộc tính cho liên kết trả phí](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).
- [Google: xác minh Search Console](https://support.google.com/webmasters/answer/9008080?hl=en), [sitemap và lập chỉ mục](https://developers.google.com/search/help/crawling-index-faq), [bảo vệ dữ liệu Analytics](https://support.google.com/analytics/answer/6004245?hl=en).
- [Cục Quản lý xuất nhập cảnh Nhật: hoạt động ngoài tư cách lưu trú](https://www.moj.go.jp/isa/applications/procedures/shikakugai_00001.html?hl=ja&lang=en), [NTA: quy định về cá nhân nộp thuế](https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2010.htm), [NTA: phạm vi thu nhập chịu thuế](https://www.nta.go.jp/english/taxes/individual/pdf/incometax_2025/01.pdf#page=7).
- [Cơ quan Tiêu dùng Nhật: minh bạch trong quảng cáo, xem Q13](https://www.caa.go.jp/policies/policy/representation/fair_labeling/faq/stealth_marketing/).

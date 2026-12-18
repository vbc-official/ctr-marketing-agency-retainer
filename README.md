# Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-marketing-agency-retainer` | **Giấy phép:** MIT

Soạn thảo Hợp đồng dịch vụ Marketing tổng thể (Digital Marketing, Performance Ads, SEO, Social Media) theo gói định kỳ (Retainer), kiểm soát quyền sở hữu tài khoản quảng cáo, ngân sách truyền thông (Media Spend) và cơ chế KPI.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp thuê Marketing Agency quản lý fanpage, sáng tạo nội dung và chạy quảng cáo Facebook/Google/TikTok hàng tháng.
- Agency ký hợp đồng dịch vụ truyền thông dài hạn (3-12 tháng) với khách hàng doanh nghiệp.
- Cần phân tách rõ Phí quản lý (Management Fee) và Ngân sách chạy quảng cáo thực tế (Media Spend), cũng như quyền sở hữu tài khoản Ads.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-marketing-agency-retainer` để thực hiện: Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng dịch vụ Marketing/Quảng cáo gắn KPI và quyền tài khoản."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại 36/2005/QH11 & Bộ luật Dân sự 2015 (hợp đồng cung ứng dịch vụ).
- Luật Quảng cáo 2012 và Luật sửa đổi 75/2025/QH15.
- Luật Sở hữu trí tuệ (quyền tác giả đối với ấn phẩm thiết kế, video, nội dung sáng tạo).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Khách hàng & Marketing Agency** | Thông tin pháp nhân, MST, người đại diện và đầu mối vận hành (Account Manager). |
| **Phạm vi dịch vụ (SOW)** | Các kênh triển khai (FB, TikTok, Google, SEO), số lượng bài viết/video/thiết kế mỗi tháng. |
| **Cơ cấu chi phí** | Phí dịch vụ/quản lý cố định hàng tháng (Retainer Fee) và Ngân sách quảng cáo (Media Budget). |
| **Chỉ số KPI cam kết** | KPI về sản lượng (Output) và KPI về hiệu quả (Reach, Click, Lead, CPL, ROAS - kèm điều kiện giả định). |
| **Quyền tài khoản & Dữ liệu** | Bên nào đứng tên Tài khoản quảng cáo (BM/Ad Account), Fanpage, Landing page và dữ liệu Lead. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Khách hàng & Marketing Agency": "<Thông tin pháp nhân, MST, người đại diện và đầu >",
  "Phạm vi dịch vụ (SOW)": "<Các kênh triển khai (FB, TikTok, Google, SEO), s>",
  "Cơ cấu chi phí": "<Phí dịch vụ/quản lý cố định hàng tháng (Retainer>",
  "Chỉ số KPI cam kết": "<KPI về sản lượng (Output) và KPI về hiệu quả (Re>",
  "Quyền tài khoản & Dữ liệu": "<Bên nào đứng tên Tài khoản quảng cáo (BM/Ad Acco>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tách bạch Phí dịch vụ (Agency Fee) và Ngân sách quảng cáo (Media Spend)
  - Quy định rõ Khách hàng thanh toán trực tiếp tiền Media Spend cho nền tảng (Facebook/Google/TikTok) bằng thẻ của Khách hàng, hoặc chuyển hộ qua Agency có đối soát hóa đơn/sao kê thực chi.
  - Xác định rõ phí quản lý của Agency tính cố định hay theo % trên tổng Media Spend.

### Bước 2: Khóa quyền sở hữu Tài khoản quảng cáo và Tài sản số
  - Bắt buộc Tài khoản quảng cáo (Business Manager/Ad Account), Pixel, Google Analytics và dữ liệu khách hàng (Leads) thuộc quyền sở hữu của Khách hàng; Agency chỉ được cấp quyền quản trị (Admin/Advertiser).
  - Quy định bàn giao toàn bộ file thiết kế gốc (AI/PSD/Video không logo) và quyền quản trị khi kết thúc hợp đồng.

### Bước 3: Thiết lập Hệ thống KPI thực tế và Cơ chế thưởng/giảm trừ
  - Phân biệt Output KPI (đảm bảo 100% số lượng bài, thiết kế, báo cáo) và Performance KPI (CPL, ROAS, lượng đơn hàng).
  - Gắn Performance KPI với các điều kiện tiên quyết từ phía Khách hàng (tốc độ tư vấn chốt đơn của đội Sale, chất lượng sản phẩm, ngân sách ads thực tế, không thay đổi giá bán đột ngột).

### Bước 4: Quy định Quy trình duyệt nội dung và Trách nhiệm bản quyền
  - Thiết lập lịch duyệt kế hoạch nội dung (Content Calendar) hàng tuần/tháng; quy định thời hạn Khách hàng phản hồi (24-48 giờ).
  - Agency cam kết sử dụng hình ảnh, font chữ, âm nhạc có bản quyền hợp pháp; Khách hàng chịu trách nhiệm về tính hợp pháp của sản phẩm và giấy phép quảng cáo.

### Bước 5: Thiết kế Nghiệm thu định kỳ hàng tháng và Chấm dứt hợp đồng
  - Quy định ngày chốt báo cáo tháng (ví dụ: ngày 05 tháng kế tiếp), lập Biên bản nghiệm thu tháng để xuất hóa đơn GTGT.
  - Cho phép chấm dứt trước hạn nếu báo trước 30 ngày hoặc nếu Agency không đạt mức KPI tối thiểu (ví dụ < 60% KPI) trong 02 tháng liên tiếp.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc xuất hóa đơn Media Spend: Nếu Agency thu hộ chi hộ tiền quảng cáo nước ngoài (Meta/Google) mà đứng tên tài khoản Agency, cần lưu ý nghĩa vụ thuế nhà thầu (FCT) và hóa đơn đầu ra hợp lệ để Khách hàng được khấu trừ chi phí.
- Công thức đánh giá KPI tháng: Hoàn thành KPI = (Tỷ lệ đạt Output x Trọng số) + (Tỷ lệ đạt Performance x Trọng số).
- Mọi dữ liệu Lead thu thập được là tài sản mật của Khách hàng; Agency không được bán hoặc sử dụng cho đối thủ cạnh tranh.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Để Agency tự lập Tài khoản quảng cáo và giữ quyền Admin duy nhất, khi chia tay Khách hàng mất toàn bộ dữ liệu Pixel và lịch sử chiến dịch.
- [!] Cam kết KPI doanh số/đơn hàng 100% lên vai Agency trong khi đội ngũ Sale, kho vận và giá bán thuộc quyền kiểm soát của Khách hàng.
- [!] Gộp chung tiền Media Spend vào Phí dịch vụ mà không xử lý thuế nhà thầu hoặc hóa đơn hợp lệ, gây rủi ro thuế cho cả hai bên.

### Checklist đầu ra bắt buộc
- [ ] Hợp đồng dịch vụ Marketing/Quảng cáo đầy đủ điều khoản Retainer và KPI.
- [ ] Bảng phân tách Output KPI, Performance KPI và điều kiện miễn trừ trách nhiệm.
- [ ] Điều khoản bảo vệ quyền sở hữu Tài khoản Ads, Pixel, dữ liệu Lead và file thiết kế gốc.
- [ ] Mẫu Biên bản nghiệm thu tháng làm căn cứ xuất hóa đơn NĐ 70/2025/NĐ-CP.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-marketing-agency-retainer.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-marketing-agency-retainer` (Windows) hoặc `~/.gemini/config/plugins/ctr-marketing-agency-retainer` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-marketing-agency-retainer/` vào `.agents/skills/ctr-marketing-agency-retainer` hoặc `.claude/skills/ctr-marketing-agency-retainer`.

### Cấu trúc tệp trong Repository
```text
ctr-marketing-agency-retainer/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-marketing-agency-retainer/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).

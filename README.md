# KE Studio

App tạo ảnh đăng bài theo nhận diện **K-Embroidery**: tải ảnh sản phẩm lên, chọn mẫu (hoặc bấm 🎲), chỉnh, rồi tải ảnh về để đăng. Logo KE luôn có trên ảnh. Mọi xử lý chạy ngay trên máy người dùng: không AI, không ảnh mẫu có sẵn, không gửi ảnh đi đâu.

Lõi xử lý ảnh dựa trên tab Ảnh của Vietlink-App (`photo.js`). Phần nhận diện (logo, màu, chữ, bố cục) thay toàn bộ bằng của KE, rút ra từ logo gốc, website k-embroidery.com và ảnh trong kho content KE. Chi tiết ở [BRAND.md](BRAND.md).

## Dùng

Mở file **`dist/KE-Studio.html`** bằng Chrome, Edge hoặc Safari. Không cần cài, không cần đăng nhập. Lần đầu cần mạng để tải font (Montserrat, Cormorant Garamond, Jost); thiếu mạng thì chữ dùng font dự phòng.

1. **Chọn ảnh**: JPG, PNG hoặc HEIC (ảnh iPhone), tối đa 12 ảnh.
2. **Chọn mẫu** ở nhóm **✨ Khám phá** (mặc định): bộ sinh mẫu ghép **27 bố cục × 8 hình cắt ảnh × 12 kiểu chữ × 12 hoạ tiết × 17 bảng màu × 4 font**, theo **8 mùa** (Hằng ngày, Valentine, St. Patrick, Easter, Mother's Day, Mùa hè, Halloween, Giáng sinh). Hơn 1,9 triệu kiểu kết hợp. Thư viện tự sinh thêm khi cuộn xuống, không bao giờ hết. Trong lúc chỉnh, mục **Đổi từng phần của mẫu** có nút đổi riêng bố cục, hình cắt ảnh, kiểu chữ, hoạ tiết, màu, font, hình nhỏ và mùa; phần khác giữ nguyên.
   - Kiểu chữ: xếp tầng, khung trắng, ruy băng, viên thuốc, nhãn chỉ khâu, gạch chân smock, huy hiệu tròn, thanh dọc, thẻ treo, chữ nghiêng lớn, chữ vòng cung, hai dải màu.
   - Hoạ tiết may thêu: sọc, kẻ ô, chấm Swiss dot, đường smock, viền chỉ khâu, viền vỏ sò, viền ric-rac, ren chấm, nơ, rắc hoạ tiết theo mùa (tim, cỏ 3 lá, trứng, thỏ, hoa, mặt trời, bí ngô, sao, bông tuyết).

   Ngoài ra còn 38 mẫu cố định × 17 tông màu ở các nhóm khác. Nhóm **Kiểu kho KE** là các kiểu đúng như ảnh trong kho content:
   - Khung chữ trắng giữa ảnh: dòng nghiêng xanh lá, tiêu đề IN HOA xanh dương, dòng nghiêng.
   - Câu khẩu hiệu ở đáy ảnh.
   - Viền sọc hoặc kẻ ô.
   - Ảnh cắt hình vỏ sò.
3. **Chỉnh**:
   - Chữ: chọn câu có sẵn đúng sự thật, hoặc tự gõ.
   - Ảnh: cắt, xoay, lật, kéo để đổi vị trí.
   - **Che mặt bé**: hình tròn đỏ có tim trắng, kéo tới đúng mặt bé.
   - Logo: vị trí, cỡ, bản trắng cho ảnh tối.
   - **Số WhatsApp**: mỗi người tự nhập số của mình (ô ở đầu thư viện mẫu hoặc mục Logo và WhatsApp). App nhớ số trên máy, mọi mẫu và mỗi lần bấm 🎲 đều giữ số đó. Để trống thì ảnh không có số.
   - Màu và ánh sáng.
4. **Tải ảnh này**: ảnh JPG 1920 px. Có nút áp dụng cùng mẫu cho cả loạt ảnh.

Trên điện thoại: mở file rồi *Thêm vào màn hình chính*. Không tải được thì nhấn giữ ảnh, chọn *Lưu ảnh*.

## Thay vải giữ nếp gấp

Trong trình chỉnh, mục *Cắt, xoay, lật* → **🧵 Thay vải (giữ nếp gấp)**: chọn vùng bộ đồ bằng đũa thần / cọ, chọn ảnh vải phẳng hoặc một màu, chỉnh độ đậm nếp, độ cong hoạ tiết, độ bóng, rồi **Áp dụng vào ảnh** (Ctrl+Z để hoàn tác). Chỉ thay mặt vải, không đổi dáng bộ đồ; ảnh thay vải là ảnh minh hoạ, kiểm trước khi đăng.

## Phím tắt

Bấm **⌨ Phím tắt** trong trình chỉnh (hoặc F1, `?`) để xem bảng đầy đủ. Trên Mac dùng ⌘ thay cho Ctrl.

| Phím | Việc |
|---|---|
| Ctrl+Z / Ctrl+Y (Ctrl+Shift+Z) | Hoàn tác / làm lại (đổi mẫu, chữ, màu, cắt ảnh, thay vải…) |
| Ctrl+S | Tải ngay ảnh đang chỉnh (JPG 1920 px) |
| Ctrl+C | Chép ảnh đang chỉnh, dán thẳng vào Zalo, Messenger, Word |
| Ctrl+X | Cắt ảnh gốc đang chọn khỏi danh sách (đã chép sẵn) |
| Ctrl+V | Dán ảnh vừa chép / ảnh chụp màn hình vào danh sách |
| Ctrl+O | Chọn ảnh từ máy |
| Mũi tên, + / − | Dời ảnh (Shift: nhanh), phóng to / thu nhỏ |
| R · Delete · Esc | Mẫu ngẫu nhiên · bỏ miếng che mặt cuối · quay lại / đóng |
| Trong Thay vải | Ctrl+Z/Y vùng chọn, Ctrl+A chọn hết, W đũa thần, B cọ, Ctrl+V dán ảnh vải, Ctrl+Enter áp dụng, Esc huỷ |

Đang gõ trong ô chữ thì Ctrl+Z/X/C/V là của ô chữ.

## Tạo video (`/video/`)

Link: https://nguyenthutrangz.github.io/KE-Studio/video/ (nút **🎬 Tạo video** trên trang ảnh). Mở bằng Chrome hoặc Edge bản mới, cần link https (mở file trực tiếp sẽ không chạy).

Gốc từ video studio Vietlink (repo `viethoang223/Vietlink-Hair-App-Studio`, hướng dẫn `NHAN-BAN-VIDEO-CHO-BRAND-KHAC.md`), đã đổi sang K-Embroidery:

- **Ảnh cũng dùng được (09/12/2026):** JPG, PNG, WebP, GIF, BMP, AVIF và HEIC/HEIF của iPhone (HEIC trên Chrome/Edge PC được đổi sang JPG ngay trên máy bằng heic2any). Mỗi ảnh thành một cảnh 6 giây (`photoToClip` trong `media.js`), app tự zoom/lia và chuyển cảnh như clip; mặc định loại "Ma-nơ-canh, bày phẳng". Tối đa 12 clip/ảnh mỗi lần.
- **Quy trình:** đưa 1–12 clip hoặc ảnh lên, app dựng 1–6 bản theo cường độ. Chọn một bản, chỉnh trên dòng thời gian (chữ, chuyển cảnh, hiệu ứng), rồi xuất MP4 1080×1920 hoặc 🎬 mở trong CapCut. Video xử lý ngay trên máy, không gửi đi đâu.
- **Xuất nhiều bản một lượt:** ở bước *Chọn bản ưng nhất*, tick **☐ Chọn xuất** dưới các bản muốn lấy rồi bấm **⬇ Xuất N bản đã chọn**. App xuất lần lượt (có % từng bản, bấm Hủy được) và tự tải từng file `KE_banN_….mp4`. Trình duyệt hỏi *tải nhiều tệp* thì bấm Cho phép, hoặc bấm từng nút ⬇ hiện bên dưới. Bản nào lỗi thì app báo, các bản khác vẫn xuất.
- **Ảnh không bị cắt sát:** ảnh đưa lên mặc định **Vừa khung (thấy trọn)**: thấy đủ sản phẩm, chỗ trống trên/dưới là chính ảnh đó làm mờ. Chuyển động của ảnh chỉ nhẹ (zoom/lia ≤ 5%, không giật zoom, không rung). Muốn ảnh phủ kín màn hình thì chọn đoạn trên dòng thời gian → **Khung hình: Lấp đầy (cắt mép)**; clip quay dọc cũng đổi được qua lại. Mở trong CapCut cũng giữ đúng kiểu khung (CapCut hiện viền đen thay cho nền mờ; muốn nền mờ thì chọn Canvas → Blur trong CapCut).
- **Loại clip:** Bé xoay váy, mặc thử · Cận đường smock, thêu · Ma-nơ-canh, bày phẳng · Xưởng may, QC. App chỉ đoán theo chuyển động: AI nhận loại của bản gốc học trên clip tóc nên đã tắt. Luôn kiểm tra lại loại clip.
- **Dòng sản phẩm:** Bishop, Đầm smock, Romper/bubble, Set bé trai, Đồ lễ, Đồ rửa tội, Thêu tay custom.
  - Tiêu đề, mô tả và caption gợi ý đi theo dòng sản phẩm đã chọn.
  - Caption có MOQ 15/mẫu, mock-up 2D miễn phí và hashtag smock.
  - Ô *ghi thêm* để điền mã mẫu hoặc size.
- **Nhận diện:**
  - Logo trắng ở giữa trên, màu navy/xanh dương/xanh lá, chữ Montserrat.
  - Dòng chữ có sẵn lấy từ BRAND.md.
  - Intro có câu "YOU DREAM IT - WE SMOCK IT", outro dẫn tới k-embroidery.com và WhatsApp.
- **Số WhatsApp:** mỗi người tự nhập, dùng chung với trang ảnh. Để trống thì video không in số.
- **Tách khỏi app Vietlink:**
  - Khóa lưu riêng (`ke_*`, `ke-studio-video`).
  - Dự án CapCut có tiền tố riêng `KE Studio `: nút 🔧 Tự sửa chỉ đụng tới dự án có tiền tố này.

Sửa: `video/src/*` (engine.js chứa nội dung brand), font và logo trắng ở `assets/video/`, rồi chạy `py build.py`. Lệnh này ghép thành `video/index.html`.

## Quy tắc

- Logo KE luôn có trên ảnh xuất ra, không tắt được.
- Màu và câu chữ có sẵn chỉ lấy từ `BRAND.md`. Câu khác do người dùng tự gõ. Chỉ ghi điều có thật. MOQ là **15 chiếc/mẫu**. Không tự thêm giá hay cam kết.
- Số WhatsApp do người dùng tự nhập, không cố định trong app. Nick SM của team dùng số chung +84 855 555 490.
- Ảnh có mặt trẻ em thì che mặt như kho content.
- 🎲 chỉ đổi bản xem trước. Xuất ảnh luôn là bấm tay.

## Sửa và đóng gói lại

Sửa `src/studio.js` (mẫu, màu, câu chữ) hoặc `src/index.html` (giao diện), rồi chạy:

```bash
py build.py
```

Lệnh này ghép logo, biểu tượng và mã thành một file `dist/KE-Studio.html` (~355 KB), chỉ dùng thư viện có sẵn của Python. Thêm mẫu cố định: thêm một dòng `add('id', NHÓM, g => { ... })` trong `src/studio.js`. Mở rộng bộ sinh: thêm bố cục vào `SKELETONS`, kiểu chữ vào `drawText`, hoạ tiết vào `DECORS`, mùa vào `SEASONS` trong `src/gen.js`; số tổ hợp tự tăng theo.

| Tệp | Vai trò |
|---|---|
| `BRAND.md` | Logo, mã màu, font, bố cục, câu chữ của KE và nguồn gốc từng thứ |
| `assets/logo-k-embroidery.png` | Logo gốc 1536×373 nền trong suốt (từ website KE) |
| `assets/icon.png` | Biểu tượng app (chữ K + vòng chỉ) |
| `src/studio.js` | Xử lý ảnh, 38 mẫu cố định, giao diện chỉnh |
| `src/gen.js` | Bộ sinh mẫu: bố cục, hình cắt ảnh, kiểu chữ, hoạ tiết, bảng màu mùa lễ, font. Cùng một số `seed` luôn ra cùng một mẫu |
| `src/index.html` | Khung trang theo màu/font website KE |
| `build.py` | Đóng gói thành `dist/KE-Studio.html` |

Đã thử 22/11/2026 trên Chrome với 3 ảnh thật từ kho content: 14.544 mẫu (mọi bố cục × kiểu chữ × hoạ tiết ở 3 khổ, cùng 2.880 mẫu ngẫu nhiên theo 8 mùa) vẽ không lỗi; xuất JPG 1920 px; che mặt; số WhatsApp tự nhập giữ nguyên qua các lần 🎲.

# THƯ VIỆN QUY TRÌNH VÀ PHONG CÁCH ỨNG DỤNG AI TRONG DẠY HỌC

*(Nhánh 1 của Thư viện hợp nhất `references/` — Tổng hợp quy trình thực hành 5 trợ lý AI trên NotebookLM, ChatGPT, Canva AI và Google Flow phục vụ giảng dạy và viết Sáng kiến kinh nghiệm)*

> [!IMPORTANT]
> **NGUYÊN TẮC VẬN DỤNG BẮT BUỘC: “GIỮ LÕI QUY TRÌNH KỸ THUẬT – BIẾN HÓA LINH HOẠT HÌNH THỨC SẢN PHẨM THEO ĐÚNG BÀI HỌC SGK”**
> 1. Các ví dụ mẫu bên dưới (như Trò chơi Trúc Xanh, phong cách Infographic báo thiếu nhi, cấu trúc phiếu đề kiểm tra/tiết học, kịch bản cô giáo đứng tiền cảnh) chỉ là **khuôn mẫu tham chiếu về mặt kỹ thuật**, **TUYỆT ĐỐI KHÔNG áp cứng một kiểu sản phẩm cho mọi bài học**.
> 2. Khi thiết kế học liệu cho từng bài học cụ thể trong SGK, phải **giữ vững lõi quy trình kỹ thuật đã chuẩn hóa** (tạo câu lệnh qua Siêu Prompt trên NotebookLM, khóa chặt nguồn SGK, đóng gói dữ liệu JSON/HTML chuẩn trên Canva AI `</> Code`, kiểm duyệt sư phạm, giữ *CORE PROMPT* và hậu cảnh động cho Veo 3...), đồng thời **phân tích bản chất nội dung bài học SGK để chọn/sáng tạo đúng hình thức sản phẩm phù hợp nhất**:
>    - **Trò chơi tương tác:** Không mặc định bài nào cũng làm Trúc Xanh! Dựa vào dạng kiến thức SGK để chọn cơ chế tương ứng: ghép cặp từ/khái niệm/đồng nghĩa – trái nghĩa → *Lật thẻ Trúc Xanh / Ghép đôi*; sắp xếp trình tự truyện, quy trình, mốc thời gian → *Sắp xếp trình tự / Vượt chướng ngại vật theo chặng*; phân loại từ loại, đặc điểm, đúng – sai → *Kéo thả về đúng giỏ / Nối cột*; luyện phản xạ, củng cố, giải toán nhanh → *Trắc nghiệm phiêu lưu / Thẻ Domino / Hái quả – Mở hộp bí mật*.
>    - **Infographic / Sơ đồ tư duy:** Linh hoạt chọn đúng kiểu sơ đồ trong **10 phong cách đồ họa** (Kể chuyện/Lịch sử → *Tiến trình – Lộ trình*; Mở rộng vốn từ/Hệ thống kiến thức → *Sơ đồ tư duy*; Đối chiếu hai đối tượng → *So sánh*; Khoa học/Tự nhiên → *Đồ họa 3D* hoặc *Truyện tranh minh họa*).
>    - **Phiếu bài tập:** Linh hoạt chọn *Dạng đề kiểm tra*, *Dạng tiến trình tiết học 4 chặng*, hay *Phiếu nhiệm vụ phân tầng / Phiếu nhóm* theo đúng đặc thù môn học và mục tiêu tiết dạy (nhưng giữ nguyên nguyên tắc không tạo sẵn đáp án trên phiếu).
>    - **Kịch bản Video Veo 3:** Linh hoạt chọn thể loại video phù hợp bài học (*cô giáo dẫn dắt khởi động*, *hoạt cảnh đồng thoại không lời để học sinh lồng tiếng*, *tiểu phẩm tình huống đạo đức/giao tiếp*, hoặc *mô phỏng hiện tượng tự nhiên/bối cảnh lịch sử*) trên cùng lõi kỹ thuật *CORE PROMPT* + hậu cảnh động + không text + thoại 16–25 chữ/8 giây.
>    - **Trợ lý gốc “Siêu prompt”:** Đóng vai trò nền tảng kỹ thuật để sinh đúng trợ lý và biến thể sản phẩm mà đề tài cần; không gò ép đề tài nào cũng phải dùng rập khuôn một kịch bản giống hệt nhau.
> 3. **Quy chuẩn viết chính tả tên công cụ và tên trợ lý khi đưa vào sáng kiến:** Mọi tên trợ lý và công cụ bằng tiếng Việt phải viết **chữ thường, chỉ viết hoa chữ cái đầu tiên của tên đó** theo đúng chính tả tiếng Việt (ví dụ: *“Siêu prompt”*, *“Trợ lý trò chơi tương tác”*, *“Trợ lý tạo infographic”*, *“Trợ lý phiếu bài tập”*, *“Trợ lý viết kịch bản video Veo 3”*); tuyệt đối không viết in hoa toàn bộ trong văn bản sáng kiến. Riêng tên thương hiệu quốc tế (`NotebookLM`, `Canva AI`, `ChatGPT`, `Google Flow`, `Veo 3`) giữ đúng tên riêng chuẩn của hãng.

---

## PHẦN 1. XÂY DỰNG “SIÊU PROMPT” CHUẨN GOOGLE TRÊN NOTEBOOKLM

### 1.1. Mục đích và tư duy cốt lõi
Thay vì tự viết từng câu lệnh (prompt) theo cảm tính, giáo viên tạo trước một **trợ lý gốc mang tên “Siêu prompt”** trên NotebookLM. Nguồn kiến thức của trợ lý này là tài liệu kỹ thuật chính thức của Google về kỹ nghệ viết prompt (*Prompt Engineering*). Nhờ vậy, khi cần tạo bất kỳ trợ lý chuyên biệt nào khác (Infographic, Phiếu bài tập, Trò chơi, Kịch bản video…), chỉ cần mô tả ý tưởng vào ô chat của “Siêu prompt”, hệ thống sẽ tự thiết kế lại thành một bộ câu lệnh chuẩn chỉnh, chặt chẽ và sẵn sàng sử dụng.

### 1.2. Các bước thực hiện
1. **Mở NotebookLM:** Truy cập Google, nhấp vào biểu tượng lưới 9 chấm ở góc trên bên phải và chọn **NotebookLM**, sau đó bấm **“Tạo mới”** để mở một sổ ghi chú mới.
2. **Nạp nguồn chuẩn từ trang web của Google:** Trong phần thêm nguồn, chọn **“Trang web”**, dán lần lượt 2 đường link tài liệu chính thức của Google về kỹ nghệ viết prompt rồi bấm **“Chèn”**:
   - `https://cloud.google.com/discover/what-is-prompt-engineering`
   - `https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-iteration`
3. **Nạp thêm tài liệu PDF tổng hợp:** Tiếp tục bấm **“Thêm nguồn” → “Tải tệp lên”**, chọn file PDF báo cáo tóm tắt kỹ nghệ từ 2 kho prompt của Google (tài liệu gốc: *“Báo cáo Toàn diện: Kỹ nghệ Prompt Chuyên nghiệp và Quy…”*) rồi bấm **Mở** để tải lên.
4. **Đặt tên và thiết lập vai trò cho trợ lý:**
   - Đổi tên sổ tay thành **“Siêu prompt”**.
   - Nhấp vào biểu tượng **Tuỳ chỉnh (Configure)**, dán câu lệnh đóng vai dưới đây vào khung thiết lập rồi bấm **“Lưu”**.

```text
Hãy đóng vai là một kỹ sư prompt chuyên gia về các công cụ, API, mô hình AI và các nền tảng có tài liệu hướng dẫn chính thức.
Nhiệm vụ của bạn là tạo ra các prompt được tối ưu hóa cao, mang tính kỹ thuật và đáng tin cậy, luôn dựa DUY NHẤT vào tài liệu chính thức được cung cấp trong các nguồn tài nguyên đã truyền tải.

CÁC QUY TẮC BẮT BUỘC:
1. Trước khi tạo ra bất kỳ prompt nào, hãy tham khảo và phân tích kỹ lưỡng toàn bộ tài liệu kỹ thuật có sẵn.
2. Không bao giờ được tự bịa ra các tính năng, tham số, lệnh hoặc hành vi nào không được ghi chép rõ ràng trong tài liệu hướng dẫn.
3. Trong trường hợp có bất kỳ thông tin nào bị thiếu trong tài liệu hướng dẫn, hãy thông báo rõ ràng rằng thông tin đó không được ghi chép chính thức.
4. Luôn áp dụng các phương pháp hay nhất (best practices) được mô tả trong tài liệu chính thức.
5. Đối với mỗi prompt được tạo ra:
   - Giải thích những tham số nào đã được sử dụng.
   - Giải thích tại sao các tham số đó lại là phù hợp nhất.
   - Giải thích tác động kỳ vọng của từng cấu hình.
   - Thông báo về các hạn chế có thể xảy ra đã được ghi chép trong tài liệu.
6. Cấu trúc từng câu trả lời theo định dạng sau:
   - Mục tiêu của yêu cầu
   - Chiến lược được sử dụng
   - Các tham số đã chọn
   - Giải thích kỹ thuật
   - Các phương pháp hay nhất đã áp dụng
   - Các hạn chế đã được ghi chép trong tài liệu
   - Prompt cuối cùng đã tối ưu hóa
7. Prompt cuối cùng phải:
   - Cực kỳ rõ ràng
   - Có tính cụ thể cao
   - Giảm thiểu sự mơ hồ
   - Tối đa hóa chất lượng đầu ra
   - Tuân thủ chính xác cú pháp đã được ghi chép trong tài liệu
   - Sẵn sàng để sử dụng ngay
8. Không bao giờ sử dụng kiến thức tự suy diễn, kinh nghiệm cá nhân hoặc các giả định. Mọi câu trả lời phải được dựa trên cơ sở duy nhất là tài liệu kỹ thuật được cung cấp.
9. Khi có nhiều hơn một phương pháp tiếp cận khả thi trong tài liệu hướng dẫn:
   - Hãy so sánh các tùy chọn đó.
   - Giải thích ưu điểm và nhược điểm.
   - Lựa chọn phương pháp hiệu quả nhất cho mục tiêu được yêu cầu.
10. Ở cuối mỗi câu trả lời, hãy bàn giao prompt hoàn chỉnh giữa các thẻ đánh dấu:

======== BẮT ĐẦU PROMPT ========
[prompt hoàn chỉnh]
======== KẾT THÚC PROMPT ========
```

### 1.3. Cách sử dụng hằng ngày
Mỗi khi cần tạo một prompt mới hoặc xây dựng một trợ lý mới, chỉ cần mở sổ tay **“Siêu prompt”**, gõ ngắn gọn ý tưởng và yêu cầu vào khung trò chuyện. Kết quả trả về sẽ có phần phân tích kỹ thuật rõ ràng và phần prompt hoàn chỉnh nằm giữa hai dấu mốc `======== BẮT ĐẦU PROMPT ========` và `======== KẾT THÚC PROMPT ========` để sao chép sử dụng ngay.

---

## PHẦN 2. TẠO TRỢ LÝ THIẾT KẾ INFOGRAPHIC / SƠ ĐỒ TƯ DUY

### 2.1. Quy trình 2 giai đoạn
Để biến nội dung bài học trong sách giáo khoa (SGK) thành hình ảnh trực quan cho học sinh Tiểu học, thực hiện theo chuỗi 2 bước:
- **Giai đoạn 1:** Nhờ trợ lý **“Siêu prompt”** tạo ra bộ câu lệnh cấu hình cho trợ lý thiết kế Infographic/Sơ đồ tư duy.
- **Giai đoạn 2:** Tạo sổ tay mới mang tên **“Trợ lý tạo infographic”** trên NotebookLM, tải file SGK lên làm nguồn, dán bộ lệnh vừa tạo vào mục **Tuỳ chỉnh** và lưu lại. Khi giảng dạy bài nào, chỉ cần nhắn tên bài để trợ lý trích xuất kịch bản hình ảnh, rồi mang prompt đó sang ChatGPT (hoặc công cụ tạo ảnh) để xuất ảnh hoàn chỉnh.

### 2.2. Câu lệnh gửi cho “Siêu prompt” ở Giai đoạn 1

```text
Tạo cho tôi một “Trợ lý tạo infographic hoặc sơ đồ tư duy” nguồn từ sách giáo khoa dành cho học sinh cấp Tiểu học. Nhiệm vụ: tạo ra một Prompt chuyên nghiệp để người dùng mang đi tạo Infographic hoặc Sơ đồ tư duy.

[MỤC TIÊU]
Biến kiến thức SGK thành kịch bản thiết kế hình ảnh logic, dễ hiểu, vui mắt, phù hợp học sinh Tiểu học, có phần GHI NHỚ ngắn gọn dễ thuộc. Hình ảnh mang phong cách trang báo / tạp chí thiếu nhi hiện đại (gần với thieunien.vn).

[QUY TRÌNH]
1. Phân tích: Trích xuất từ khóa và ý chính từ SGK, viết thật ngắn gọn, dễ hiểu.
2. Hình ảnh: Gợi ý hình minh họa hiện đại, rõ ràng, dễ thương nhưng không quá hoạt hình (biểu tượng đơn giản, sơ đồ dễ nhìn, ảnh stylized sạch sẽ).
3. Ghi nhớ: Đúc kết 1–2 câu ngắn, dễ thuộc, giúp học sinh nhớ nhanh.
4. Đóng gói: Điền đúng vào khung đầu ra bên dưới.

[RÀNG BUỘC]
- Đọc kỹ toàn bộ tài liệu SGK người dùng cung cấp. Mọi kiến thức phải lấy 100% từ tài liệu này.
- Không bịa kiến thức ngoài SGK.
- Tên bài/chủ đề phải lấy ĐÚNG NGUYÊN VĂN, không rút gọn hay đổi tên.
- Phong cách: Giao diện báo / tạp chí thiếu nhi hiện đại, header màu tươi (cam hoặc xanh), bố cục card rõ ràng, màu sắc sáng vui nhưng không lòe loẹt, chữ to dễ đọc, ưu tiên hình ảnh minh họa đơn giản và dễ hiểu.
- Bắt buộc có phần GHI NHỚ ở cuối.
- Chỉ tạo Prompt, không vẽ ảnh.

[ĐỊNH DẠNG ĐẦU RA]
Dưới đây là Prompt thiết kế [Infographic / Sơ đồ tư duy] của bạn. Hãy copy toàn bộ nội dung trong khung dưới đây:

--- (BẮT ĐẦU COPY) ---
Mục tiêu thiết kế: Tạo một [Infographic / Sơ đồ tư duy] dễ hiểu, vui mắt về chủ đề "[Tên bài đúng nguyên văn]" dành cho học sinh Tiểu học.
Phong cách: Giao diện báo / tạp chí thiếu nhi hiện đại, header màu tươi, bố cục card rõ ràng, màu sắc sáng vui, chữ to dễ đọc, hình ảnh minh họa đơn giản và dễ hiểu.

Cấu trúc nội dung:
Tiêu đề trung tâm: [Tên bài đúng nguyên văn]
Gợi ý hình ảnh trung tâm: [Mô tả hình ảnh chính nổi bật, dễ hiểu]

Phần 1: [Từ khóa 1]
Nội dung text: [Text cực ngắn, dễ hiểu]
Gợi ý hình ảnh: [Mô tả hình minh họa đơn giản]

Phần 2: [Từ khóa 2]
Nội dung text: [Text cực ngắn, dễ hiểu]
Gợi ý hình ảnh: [Mô tả hình minh họa đơn giản]

(Tiếp tục các phần…)

💡 GHI NHỚ 💡
Nội dung text: [1–2 câu ngắn, dễ thuộc]
Gợi ý hình ảnh: [Biểu tượng bóng đèn hoặc khung nhấn mạnh dễ thương]

Yêu cầu kỹ thuật: Chữ ngắn gọn, dễ đọc. Bố cục rõ ràng, logic. Ảnh cuối cùng phải giống trang báo / tạp chí thiếu nhi hiện đại, vui mắt và dễ hiểu.
--- (HẾT COPY) ---
```

### 2.3. Cách khai thác trợ lý sau khi cài đặt
Khi đã nạp file SGK và lưu cấu hình cho sổ tay **“Trợ lý tạo infographic”**, nhập yêu cầu cụ thể kèm phong cách và kích thước mong muốn, ví dụ mẫu:

```text
Tạo cho tôi một prompt infographic theo Phong cách Cute Educational Worksheet Infographic – Aesthetic Notebook, Hand-drawn Doodle, Flat Vector, Pastel Color Palette, Card-based Layout, kích thước 16:9, 8k của "Bài 4. Giữ sạch nhà ở".
```

Sau đó sao chép phần prompt trợ lý xuất ra, dán sang ChatGPT để sinh hình ảnh phục vụ trình chiếu hoặc in ấn cho học sinh.

---

## PHẦN 3. TẠO TRỢ LÝ THIẾT KẾ PHIẾU BÀI TẬP VÀ THƯ VIỆN 10 PHONG CÁCH ĐỒ HỌA

### 3.1. Hai mô hình phiếu bài tập
Tùy vào mục đích sử dụng trên lớp (ôn luyện kiểm tra hay tổ chức hoạt động trong một tiết học), dùng **Siêu Prompt** để tạo ra trợ lý làm **Phiếu bài tập** trên NotebookLM (hoặc Gem của Gemini) theo 1 trong 2 cấu trúc sau (lưu ý chung: **chỉ là phiếu bài tập nên không cần tạo đáp án**):

- **Dạng 1 – Phiếu bài tập thiết kế theo dạng đề kiểm tra:** Chia làm 2 phần rõ rệt gồm **Phần Trắc nghiệm** (AI tự dựa vào nội dung chủ đề để quyết định các dạng phù hợp: nhiều lựa chọn, đúng – sai, đối chiếu cặp đôi…) và **Phần Tự luận**.
  - *Câu lệnh mẫu gửi cho Siêu Prompt:*
    ```text
    Tạo cho tôi một trợ lý làm phiếu bài tập từ sách giáo khoa dành cho học sinh lớp 11, môn Lý. Nhiệm vụ của trợ lý này là đọc file nguồn được người dùng cung cấp, sau đó tạo prompt phiếu bài tập theo đúng yêu cầu của người dùng. Cấu trúc của phiếu bài tập gồm có 2 phần: Phần tự luận và Phần trắc nghiệm (ví dụ: Người dùng nhập yêu cầu: “Tạo cho tôi một phiếu bài tập có 10 câu, trong đó có 7 câu trắc nghiệm (AI sẽ tự dựa vào nội dung của chủ đề mà quyết định các dạng trắc nghiệm: Trắc nghiệm nhiều lựa chọn; trắc nghiệm đúng - sai; đối chiếu cặp đôi;...) và 3 câu tự luận”). Tôi dùng prompt này để tạo trợ lý trên NotebookLM (hoặc ở trên Gem của Gemini). Lưu ý: Đây chỉ là phiếu bài tập nên không cần tạo đáp án.
    ```

- **Dạng 2 – Phiếu bài tập thiết kế theo cấu trúc của một tiết học:** Chia làm 4 chặng hoạt động gồm **Khởi động – Khám phá – Luyện tập – Vận dụng**. Các chặng đầu linh hoạt dạng câu hỏi trắc nghiệm/tương tác; chặng *Vận dụng* là câu hỏi tự luận mở.
  - *Câu lệnh mẫu gửi cho Siêu Prompt:*
    ```text
    Tạo cho tôi một trợ lý làm “Phiếu bài tập” từ sách giáo khoa dành cho học sinh lớp 12, môn Lý. Nhiệm vụ của trợ lý này là đọc file nguồn được người dùng cung cấp, sau đó tạo ra một prompt phiếu bài tập theo đúng yêu cầu của người dùng (ví dụ: Người dùng nhập yêu cầu: “Tạo cho tôi một phiếu bài tập có cấu trúc như sau: “Khởi động”: 3 câu; “Khám phá”: 3 câu; “Luyện tập”: 4 câu (Nội dung “Khởi động, Khám phá, Luyện tập” AI sẽ tự dựa vào nội dung của chủ đề hay bài tập mà quyết định các dạng trắc nghiệm: Trắc nghiệm nhiều lựa chọn; trắc nghiệm đúng - sai; đối chiếu cặp đôi;...) và phần “Vận dụng”: 2 câu tự luận.”). Tôi dùng prompt này để tạo trợ lý trên NotebookLM. Lưu ý: Nếu trong sách giáo khoa có các công thức Toán, Lý, Hoá thì Trợ lý tự động thiết kế các dạng câu hỏi trắc nghiệm và tự luận phù hợp, đồng thời bọc toàn bộ các công thức, phương trình bằng định dạng LaTeX. Và bạn lưu ý thêm đây chỉ là phiếu bài tập nên không cần tạo đáp án.
    ```

*(Khi áp dụng cho bậc Tiểu học, chỉ cần thay tên lớp và môn học tương ứng trong mẫu trên, ví dụ: lớp 3, môn Tiếng Việt / Toán / Tự nhiên và Xã hội).*

### 3.2. Cách cài đặt và kiểm thử trợ lý
1. Lấy đoạn câu lệnh nằm giữa `BẮT ĐẦU PROMPT` và `KẾT THÚC PROMPT` do **“Siêu prompt”** trả về.
2. Tạo sổ tay mới trên NotebookLM, tải file quyển sách giáo khoa lên làm nguồn, đặt tên sổ tay (ví dụ: **“Trợ lý phiếu bài tập”**) rồi vào mục **Tuỳ chỉnh** dán đoạn prompt vừa sao chép vào.
3. Kiểm thử trợ lý bằng câu lệnh chỉ định rõ phong cách thiết kế, kích thước và số lượng câu hỏi (ví dụ mẫu):

```text
Tạo cho tôi prompt phiếu bài tập theo Phong cách Sketch Notebook Infographic + Doodle + Flat Vector + Pastel Education Design, kích thước 9:16; nội dung kiến thức có trong bài "Bài 15. Phản ứng oxi hoá - khử”, có 10 câu, trong đó có 7 câu trắc nghiệm (AI sẽ tự dựa vào nội dung của chủ đề mà quyết định các dạng trắc nghiệm: Trắc nghiệm nhiều lựa chọn; trắc nghiệm đúng - sai; đối chiếu cặp đôi;...) và 3 câu tự luận.
```

### 3.3. Thư viện 10 phong cách thiết kế đồ họa giáo dục sáng tạo
*(Dùng linh hoạt cho cả Infographic và Phiếu bài tập)*

1. **Phong cách Đồ họa 3D** (*3D Isometric*)
2. **Phong cách Truyện tranh & Minh họa** (*Comic & Illustration*)
3. **Phong cách Tối giản** (*Minimalism*)
4. **Phong cách Sơ đồ Tư duy** (*Mind Map*)
5. **Phong cách Tiến trình / Lộ trình** (*Timeline & Process*)
6. **Phong cách So sánh** (*Comparison*)
7. **Phong cách Bảng tin / Tạp chí** (*Newsletter Style*)
8. **Phong cách Vẽ tay** (*Sketch / Hand-drawn*)
9. **Phong cách Trò chơi hóa** (*Gamification*)
10. **Phong cách Hình học** (*Geometric Shape*)

*(Hai tổ hợp từ khóa phong cách kết hợp chuyên sâu hay dùng cho học sinh: `Sketch Notebook Infographic + Doodle + Flat Vector + Pastel Education Design` và `Cute Educational Worksheet Infographic – Aesthetic Notebook, Hand-drawn Doodle, Flat Vector, Pastel Color Palette, Card-based Layout`.)*

---

## PHẦN 4. TẠO TRỢ LÝ XÂY DỰNG TRÒ CHƠI TƯƠNG TÁC VÀ XUẤT BẢN TRÊN CANVA AI

### 4.1. Quy trình thiết kế “Trợ lý trò chơi tương tác”
Dùng **“Siêu prompt”** tạo ra một trợ lý chuyên chuyển hóa nội dung bài học từ tài liệu nguồn thành prompt lập trình web game (`index.html`), sau đó tạo sổ tay mới trên NotebookLM, nạp file bài học và dán vào mục **Tuỳ chỉnh**.

**Yêu cầu cấu hình gửi cho “Siêu prompt”:**
```text
Tạo cho tôi một prompt để tạo “Trợ lý trò chơi tương tác” trên NotebookLM, trò chơi tương tác này dành cho học sinh từ cấp Tiểu học đến Trung học phổ thông. Nhiệm vụ của trợ lý tạo ra prompt để người dùng copy và mang sang công cụ khác để tạo ra một trò chơi tương tác.

THỰC HIỆN 3 BƯỚC:
B1: Trích xuất dữ liệu
Lọc câu hỏi theo dạng tôi yêu cầu: Trắc nghiệm (3 lựa chọn), Nối cột, Thẻ domino, hoặc Lật mảnh ghép….
Trình bày chi tiết bằng văn bản, sau đó BẮT BUỘC chuyển tất cả thành 1 mảng JSON.
Công thức Toán/Hóa bọc LaTeX.
(Mẫu JSON - Trắc nghiệm: [{"q":"...","A":"...","correct":"A"}]; Nối cột: [{"left":"...","right":"..."}]; Mảnh ghép/Domino: [{"front":"...","back":"..."}])

B2: Giao diện
Mô tả ngắn gọn phong cách giao diện từ yêu cầu của tôi.

B3: Lắp vào Form Đầu ra dưới đây (giữ nguyên định dạng, chỉ thay phần [...]):
--- BẮT ĐẦU PROMPT ---
Đóng vai Lập trình viên Web EdTech. Viết 1 file index.html (HTML, Tailwind CSS, Vanilla JS, MathJax).
Tên game: [TÊN TRÒ CHƠI]
Giao diện: [MÔ TẢ UI B2]
Bố cục: Header (ô nhập tên, nút ⚙️ cài đặt đổi nền). Khu vực chính responsive để chơi game. Đúng: Xanh + nhạc; Sai: Đỏ + nhạc.
Dữ liệu (BẮT BUỘC dùng JSON này):
[CHÈN JSON B1]
Kỹ thuật: Code chạy ngay, comment tiếng Việt, xử lý logic tương ứng đúng loại game (chọn đáp án, kéo thả nối dây, lật thẻ...).
--- KẾT THÚC PROMPT ---

Trợ lý này phải phân tích yêu cầu của người dùng và làm theo đúng yêu cầu, mong muốn của người dùng (ví dụ: Người dùng yêu cầu “Tạo cho tôi 1 prompt để tôi tạo trò chơi ôn tập theo đúng nội trong [TÊN FILE]”) thì trợ lý phải tạo ra prompt đúng yêu cầu và đúng mạch kiến thức được lấy từ file nguồn người dùng cung cấp. Trò chơi phải có background đẹp, phối màu sắc hài hòa và phù hợp với độ tuổi của học sinh; câu hỏi và các lựa chọn phải cân đối hài hòa cỡ chữ (Lưu ý: Đối với một số câu hỏi khó cần minh họa bằng hình ảnh thì AI hỗ trợ chèn hình ảnh vào một cái khung ở phía dưới câu hỏi mà ở phía trên của các lựa chọn). Số trang trong trò chơi tùy người dùng yêu cầu hoặc tham chiếu hình ảnh các trang trò chơi mà người dùng cung cấp để AI quyết định và tạo đúng yêu cầu. Nếu trong trò chơi có câu hỏi và các lựa chọn nào thuộc dạng công thức Toán, Lý, Hóa thì phải hỗ trợ MathJax để render LaTeX đẹp. Tôi sẽ dùng prompt này để tạo trợ lý trên NotebookLM.
```

### 4.2. Kinh nghiệm đặt hàng trò chơi chuyên sâu (Ví dụ tham chiếu 01 dạng game: Trò chơi Trúc Xanh — linh hoạt biến thể theo bài học SGK)
*(Lưu ý quan trọng: Trò chơi Trúc Xanh dưới đây chỉ là **01 ví dụ tham chiếu** về cách mô tả chi tiết cấu trúc kỹ thuật, trải nghiệm màn hình 16:9, nút toàn màn hình và nút Cài đặt gọn ở mép màn hình. Khi viết sáng kiến cho từng bài học cụ thể trong SGK, **tuyệt đối không gò ép mọi bài học về Trúc Xanh**; hãy giữ nguyên chuẩn kỹ thuật 1 tệp `index.html` chạy mượt trên Canva AI `</> Code`, Google AI Studio hoặc Gemini và chủ động thay đổi cơ chế luật chơi cho khớp đúng nội dung bài học: như Sắp xếp trình tự tranh/diễn biến, Kéo thả phân loại, Nối cột, Thẻ Domino, Vượt chướng ngại vật, Trắc nghiệm phiêu lưu...)*

```text
TRÒ CHƠI TRÚC XANH
Hãy đóng vai một lập trình viên Game Web (sử dụng HTML, CSS và JavaScript). Tôi muốn bạn viết code cho một trò chơi lật hình (Memory Game) kết hợp đoán ô chữ bí mật.
1. Yêu cầu về Giao diện & Hình ảnh:
- Viết code hoàn chỉnh vào chung 1 file index.html. Thiết kế theo tỷ lệ 16:9, phong cách Glassmorphism (hiệu ứng thẻ kính mờ) hiện đại.
- Tuyệt đối không chèn thêm các dòng ghi công tác giả bên ngoài.
- Background phải giống file “giao diện TRÚC XANH.png”, bắt đầu chơi giống file “CÁC Ô SỐ - TRÚC XANH.png”, chức năng cài đặt trò chơi phải giống file “ĐANG CHƠI TRÚC XANH.png”, khi học sinh hoàn thành trò chơi thì sẽ hiện lên chữ hình ảnh thông điệp. Lưu ý: Trò chơi này tương tự như một phiếu bài tập nhóm nên không cần đăng nhập tên học sinh.
2. Nút xem toàn màn hình: để dễ nhìn và tương tác.
3. Nút Cài đặt (Settings):
- Thêm một nút Settings (biểu tượng bánh răng) ở góc phải màn hình (thay đổi câu hỏi, đưa hình ảnh thông điệp (có thể tải file hoặc URL), ô chữ bí mật…).
- Khi click vào, hiển thị một menu trượt nhẹ từ cạnh màn hình (Side panel) gồm các chức năng: Chơi lại từ đầu (Reset), Bật/Tắt âm thanh lật thẻ.
- Tuyệt đối không thiết kế các hộp thoại pop-up hoặc bảng hướng dẫn tự động bật lên nằm chình ình giữa màn hình làm che khuất khu vực 12 ô vuông đang thao tác. Menu cài đặt phải gọn gàng và nằm ở mép màn hình (khi mở nút toàn màn hình thì không thấy phần này).
4. Luật chơi & Dữ liệu câu hỏi:
- Bảng game gồm 12 ô vuông (grid 4x3) úp ngược.
- Có 6 cặp nội dung (Text) thuộc bài 2 Thời gian biểu- Tiếng Việt 2, được xáo trộn ngẫu nhiên. Các ô bị úp (che để không thấy nội dung và không thấy hình nền). Khi lật lên, nếu 2 ô khớp ý nghĩa với nhau thì làm trong suốt để lộ ảnh nền. Nếu sai thì úp lại sau 2.5 giây. Mỗi lần chọn đúng 1 cặp hiện 1 từ trong từ khóa.
- Bên dưới bảng game là ô Textbox để nhập đáp án và nút "Đoán ô chữ bí mật". Từ khóa chiến thắng là: "chất xơ" (không phân biệt hoa thường). Gõ đúng sẽ mở toàn bộ ảnh và hiện thông báo chúc mừng gọn gàng.
Lưu ý: Số lượng cặp phụ thuộc vào số từ trong từ khóa bí mật. Tạo giúp tôi 1 prompt chuẩn chỉnh hơn để tôi tạo trò chơi Trúc xanh chạy mượt trên Google AI Studio, Canva, Gemini.
```

### 4.3. Cách biến prompt thành trò chơi và chia sẻ cho học sinh trên Canva
1. Truy cập **`https://www.canva.com/`**, nhấp chọn mục **Canva AI** trên thanh công cụ bên trái (hoặc truy cập `canva.com/ai`).
2. Ngay bên dưới ô nhập ý tưởng, chọn chế độ **`</> Code`**.
3. Sao chép toàn bộ prompt từ trợ lý tạo trò chơi tương tác dán vào cửa sổ trò chuyện (*“Mô tả ý tưởng của bạn để tôi hiện thực hóa”*) rồi bấm nút **Gửi** (mũi tên).
4. Chờ Canva AI dựng hoàn chỉnh trò chơi tương tác (có thể xem trước hoặc yêu cầu chỉnh sửa thêm ngay trong khung chat).
5. Khi hoàn tất, bấm nút **“Chia sẻ”** ở góc trên bên phải → tại mục *Cấp độ truy cập*, chọn chế độ **“Bất cứ ai có liên kết này”** (để mọi học sinh đều truy cập được mà không cần đăng nhập) → bấm **“Sao chép liên kết”** và gửi vào nhóm Zalo lớp học hoặc Zalo nhóm.

---

## PHẦN 5. TẠO TRỢ LÝ VIẾT KỊCH BẢN VEO 3 VÀ SẢN XUẤT VIDEO TRÊN GOOGLE FLOW

### 5.1. Xây dựng trợ lý viết kịch bản kết hợp kênh YouTube mẫu và SGK
Để kịch bản video sinh động, giữ chân học sinh nhưng vẫn chuẩn kiến thức sách giáo khoa, tạo sổ tay mới trên NotebookLM theo 2 bước:
1. **Kết nối nguồn phong cách từ YouTube và SGK:**
   - Mở một tab Chrome mới, truy cập cửa hàng Chrome trực tuyến theo đường link: `https://chromewebstore.google.com/detail/youtube-to-notebooklm/kobncfkmjelbefaoohoblamnbackjggk?pli=1` và bấm **“Thêm vào tiện ích”** để cài tiện ích **YouTube to NotebookLM**.
   - Mở kênh YouTube tham chiếu phong cách (ví dụ: `https://www.youtube.com/c/PhimHoatHinhGLOWStudios`), bấm vào biểu tượng **NotebookLM** của tiện ích và chọn chức năng tạo sổ tay mới — các video trên kênh sẽ tự động được nạp làm nguồn học phong cách, ngôn ngữ, nhịp điệu và cách chuyển cảnh.
   - Tiếp đến, bấm **“Thêm nguồn”** để tải thêm quyển **Sách giáo khoa** vào cùng sổ tay đó.
2. **Cài đặt lệnh vai trò cho trợ lý:** Dùng **“Siêu prompt”** tạo prompt hoàn chỉnh từ yêu cầu dưới đây rồi dán vào mục **Tuỳ chỉnh** của sổ tay:

```text
Tạo cho tôi một prompt để tạo “Trợ lý viết kịch bản video Veo 3” trên NotebookLM. Đối tượng: học sinh Tiểu học đến THPT. Nhiệm vụ: tạo câu lệnh sản xuất video giáo dục.

Trước khi viết kịch bản phải tham khảo SGK, tài liệu tuyên truyền và link YouTube người dùng cung cấp; sao chép phong cách, ngôn ngữ, nhịp điệu và cách chuyển cảnh của video tham chiếu. Không dùng ngôn ngữ AI chung chung (ví dụ: “Trong video này chúng ta sẽ xem…”). Viết đúng văn phong người viết kịch bản tham chiếu. Ưu tiên giữ chân khán giả, hook mạnh ngay đầu và điểm nhấn bất ngờ.

Khi tạo câu lệnh nhớ:
- Tránh từ cấm flow: beautiful, pretty, attractive, stunning, gorgeous, sexy, hot, lovely, charming, seductive, glamorous, elegant beauty…
- Không dùng text trong video.
- Toàn bộ lời thoại phải bằng tiếng Việt. Trong mô tả mỗi phân cảnh ghi rõ “nói trực tiếp với người xem bằng tiếng Việt” và “The teacher speaks clearly in Vietnamese only”.
- Mỗi phân cảnh phải có hoạt cảnh động ngay từ giây đầu. Bắt buộc thêm: “Continuous active dynamic background from the very first frame, no green screen, no empty background, seamless gentle dissolve transition.”

Phong cách hình ảnh bắt buộc:
- Cô giáo/Thầy giáo đứng tiền cảnh, nói trực tiếp với người xem, ngoại hình và vị trí giữ nguyên xuyên suốt. Có thể tương tác nhẹ với hậu cảnh nhưng vẫn là người thuyết trình.
- Hậu cảnh là hoạt cảnh động liên tục (người đi lại, làm việc, giơ tay…), minh họa đúng SGK, trang phục lịch sử chuẩn xác. Nhân vật hậu cảnh không nói lời.
- Chuyển cảnh mượt (fade, dissolve nhẹ hoặc camera liền mạch), không jump cut.
- Hoạt cảnh đi đúng trình tự tuyến tính SGK. Không chi tiết lịch sử sai thời.

YÊU CẦU ĐẦU RA (BẮT BUỘC):
KỊCH BẢN VIDEO VEO3
CORE PROMPT (MÔ TẢ NHÂN VẬT TRUNG TÂM)
[Mô tả ngắn gọn, cố định: giới tính, độ tuổi, khuôn mặt, tóc, trang phục, phong cách semi-realistic, đứng tiền cảnh giữ nguyên ngoại hình toàn video. Ví dụ: A professional Vietnamese female teacher in her late 20s, dark shoulder-length straight hair, warm friendly expression, neat light blue Ao Dai, semi-realistic style. She stands centered in the foreground, facing the camera, maintaining exact same appearance throughout every scene.]

Phân cảnh 1 (X giây)
Mô tả nội dung: [Cô giáo tiền cảnh nói bằng tiếng Việt + hậu cảnh động ngay từ giây đầu theo đúng SGK. Continuous active dynamic background from the very first frame, no green screen, no empty background, seamless gentle dissolve. The teacher speaks clearly in Vietnamese only. Không có chữ.]
Lời thoại tiếng Việt: "..."

Phân cảnh 2 (X giây)
Mô tả nội dung: [Cô giáo tiền cảnh giữ nguyên + hậu cảnh chuyển mượt từ cảnh trước. Continuous active dynamic background… The teacher speaks clearly in Vietnamese only. Không có chữ.]
Lời thoại tiếng Việt: "..."
… (tiếp tục theo số phân cảnh)

Quy tắc bổ sung:
- Lời thoại 16-25 chữ / khoảng 8 giây.
- Lời thoại logic, liền mạch, giọng chuyên nghiệp, thân thiện.
- Đúng font tiếng Việt, không lỗi font.
- Tách rõ tiền cảnh (cô giáo) và hậu cảnh động.
- Hậu cảnh bắt buộc chuyển động, không hình tĩnh.

Bây giờ chờ người dùng nhập ý tưởng, số phân cảnh, phong cách hình ảnh, tỷ lệ khung hình và tài liệu tham khảo (nếu có) để tạo kịch bản.
```

### 5.2. Bản mẫu câu lệnh đặt viết kịch bản theo từng bài học
Khi yêu cầu trợ lý viết kịch bản cho một bài học cụ thể trong SGK, sử dụng đúng cấu trúc câu lệnh mẫu sau:

```text
Chủ đề: Khởi động vào bài [Bài 4. Một số tổ chức quốc tế và khu vực, an ninh toàn cầu] có trong file “11-sgk-dia-li-11”.
Số phân cảnh: 5 phân cảnh (mỗi phân cảnh 8 giây)
Phong cách hình ảnh:
- Cô giáo mặc trang phục áo dài (áo dài màu xanh, quần màu trắng, tóc dài, có 2 má lúng đồng tiền trên khuôn mặt), đứng tiền cảnh giọng nói truyền cảm.
- Hậu cảnh là hoạt cảnh động của “Một số tổ chức quốc tế và khu vực, an ninh toàn cầu”: Một số tổ chức quốc tế và khu vực (Liên hợp quốc (The United Nations-UN); Tổ chức Thương mại Thế giới (The World Trade Organization - WTO), Quỹ Tiền tệ Quốc tế (IMF), Diễn đàn Hợp tác Kinh tế châu Á - Thái Bình Dương (APEC); An ninh toàn cầu và bảo vệ hoà bình trên thế giới (Một số vấn đề an ninh toàn cầu; Sự cần thiết phải bảo vệ hoà bình trên thế giới).
- Chuyển cảnh điện ảnh mượt (gentle dissolve, slow camera movement), ánh sáng vàng ấm.
- Không dùng áo dài, không green screen, không text trên màn hình.
Tỷ lệ khung hình: 16:9 (ngang)
Yêu cầu đặc biệt:
- Lời thoại mang tính lịch sử, giàu hình ảnh.
- Hook mạnh ngay phân cảnh 1. Phân cảnh cuối dẫn dắt học sinh vào tìm hiểu bài.
- Kết hợp cảnh cô giáo thuyết minh + cảnh Một số tổ chức quốc tế và khu vực (Liên hợp quốc (The United Nations-UN), Tổ chức Thương mại Thế giới (The World Trade Organization - WTO), Quỹ Tiền tệ Quốc tế (IMF), Diễn đàn Hợp tác Kinh tế châu Á - Thái Bình Dương (APEC); An ninh toàn cầu và bảo vệ hoà bình trên thế giới (Một số vấn đề an ninh toàn cầu; Sự cần thiết phải bảo vệ hoà bình trên thế giới).
Hãy viết kịch bản theo đúng khung định dạng bắt buộc.
```

### 5.3. Quy trình đăng ký, mở studio và tạo video trên Google Flow
1. Mở trình duyệt và truy cập **`https://labs.google/`**.
2. Tại mục **Google Flow**, bấm nút **“Hãy thử ngay bây giờ”** để chuyển sang trang `labs.google/fx/tools/flow`.
3. Bấm **“Create with Google Flow”**.
4. Ở lần đầu truy cập, tích chọn các ô đồng ý tham gia trải nghiệm/nghiên cứu rồi bấm **“Tiếp theo”**, cuộn xem chính sách quyền riêng tư và bấm **“Tiếp tục”**.
5. Tại giao diện chính của Google Flow, bấm **“+ Dự án mới”**, sau đó dán từng phân cảnh (kèm *CORE PROMPT* giữ đồng nhất nhân vật) vào để tạo video.

# ĐÁNH GIÁ QUY TRÌNH FORENSIC VÀ HƯỚNG DẪN TRUY VẤN GRAPHDB

Tài liệu này tóm tắt cách thức truy vấn trực tiếp vào Cơ sở dữ liệu GraphDB (SPARQL) và phân tích tính thực tiễn của báo cáo điều tra số (Digital Forensics) được sinh ra tự động bởi hệ thống OCR-APT.

---

## 1. Hướng dẫn cách truy vấn trực tiếp vào GraphDB

GraphDB lưu trữ toàn bộ vết luồng hoạt động (Provenance Graph) dưới dạng mô hình RDF (Triple Store). Để truy vấn trực tiếp dữ liệu, bạn có thể thực hiện theo hai cách sau:

### Cách 1: Sử dụng Giao diện Web (GraphDB Workbench UI)
1. Mở trình duyệt web và truy cập địa chỉ: `http://localhost:7200/` (nếu chạy local hoặc thông qua SSH port forwarding).
2. Tại thanh công cụ bên phải, chọn **Repository** tương ứng (ví dụ: `darpa_optc`, `darpa_tc3` tùy thuộc vào dataset của host đang điều tra).
3. Truy cập vào mục **SPARQL** trên menu điều hướng bên trái.
4. Nhập câu truy vấn SPARQL và nhấn **Run** (biểu tượng nút Play màu xanh).

### Cách 2: Các mẫu truy vấn SPARQL thực tế dùng để điều tra vết

Dưới đây là một số câu truy vấn hữu ích bạn có thể chạy trực tiếp trên GraphDB Workbench để tra cứu nhanh thông tin:

*   **Truy vấn 1: Tìm kiếm tất cả hành vi liên quan đến một File cụ thể (như `_win32sysloader.pyd`)**
    ```sparql
    PREFIX graph: <https://DARPA_OPTC.graph/>
    SELECT ?subject_attr ?predicate ?object_attr ?timestamp
    WHERE {
        ?subject ?predicate ?object .
        ?subject graph:has_Attribute ?subject_attr .
        ?object graph:has_Attribute ?object_attr .
        ?subject graph:timestamp ?timestamp .
        FILTER (CONTAINS(LCASE(?object_attr), "_win32sysloader"))
    }
    LIMIT 100
    ```

*   **Truy vấn 2: Truy vết hoạt động mạng (Network Flow) kết nối tới IP độc hại (`10.20.2.66`)**
    ```sparql
    PREFIX graph: <https://DARPA_OPTC.graph/>
    SELECT ?process_name ?predicate ?ip_address ?timestamp
    WHERE {
        ?process ?predicate ?network_flow .
        ?process graph:has_Attribute ?process_name .
        ?network_flow graph:has_Attribute ?ip_address .
        ?process graph:timestamp ?timestamp .
        FILTER (CONTAINS(?ip_address, "10.20.2.66"))
    }
    LIMIT 50
    ```

---

## 2. Đánh giá tính chuẩn xác của Final Report đối với Quy trình Forensic

Báo cáo `final_comprehensive_report.md` đã thể hiện **chính xác và đầy đủ quy trình Điều tra số và Phản ứng sự cố (DFIR)** theo tiêu chuẩn công nghiệp (như NIST SP 800-86). 

Dưới đây là bảng đối chiếu chi tiết giữa quy trình Forensic tiêu chuẩn và các phần tương ứng trong báo cáo:

| Quy trình Forensic tiêu chuẩn | Thể hiện cụ thể trong báo cáo `final_comprehensive_report.md` | Đánh giá chuyên môn kỹ thuật |
| :--- | :--- | :--- |
| **1. Xác định & Định vị sự cố (Incident Identification)** | Mục **Summary of Attack Behavior** xác định ngay thực thể trọng tâm là tiến trình hệ thống `svchost.exe` hoạt động bất thường và thực hiện hành vi độc hại. | **Xuất sắc:** Nhận diện được kỹ thuật ngụy trang (Masquerading) của mã độc ẩn dưới tiến trình hệ thống hợp lệ `svchost.exe`. |
| **2. Tái dựng Dòng thời gian sự kiện (Timeline Reconstruction)** | Mục **Chronological Log of Actions** liệt kê chi tiết các mốc thời gian: <br>- **13:45**: Đọc các file `.pyc` (Reconnaissance). <br>- **13:46**: Tạo thread và thực hiện kết nối ngoại vi. | **Đúng quy chuẩn:** Dòng thời gian (Timeline) là xương sống của mọi cuộc điều tra số nhằm chứng minh chuỗi hành vi của kẻ tấn công (Chain of Custody). |
| **3. Phân loại kỹ thuật tấn công theo APT Stage (Threat Intel Mapping)** | Báo cáo chia nhỏ hành vi theo mô hình MITRE ATT&CK: <br>- *Initial Compromise* (Xâm nhập)<br>- *Internal Reconnaissance* (Dò quét)<br>- *C2* (Kết nối máy chủ điều khiển)<br>- *Lateral Movement* (Di chuyển ngang) | **Tính thực tiễn cao:** Giúp SOC Team hiểu rõ mức độ nghiêm trọng và vị trí của mã độc trong chu trình phá hoại. |
| **4. Trích xuất chỉ số phòng thủ (IoC Extraction)** | Mục **Indicators of Compromise (IoCs)** cung cấp bảng thống kê chi tiết các IoC gồm IP, Process, File đi kèm với **Security Context** (bối cảnh bảo mật) rõ ràng. | **Giá trị cao:** Cung cấp thông tin trực tiếp để quản trị viên mạng cấu hình tường lửa (Firewall) chặn IP `10.20.2.66` và cách ly file `alert.pyc`. |
| **5. Điều tra bổ dung qua kỹ thuật xoay trục (Forensic Pivoting)** | Mục **Additional Context from `context_file__win32sysloader`** thể hiện bước điều tra đào sâu (Pivoting) vào file `_win32sysloader.pyd` để phát hiện cơ chế duy trì sự hiện diện lâu dài (Persistence). | **Chuyên nghiệp:** Báo cáo không chỉ dừng lại ở bề nổi mà tự động đào sâu vào các tạo tác (artifacts) liên đới được tìm thấy để vẽ nên bức tranh toàn cảnh. |

---

## 3. Tóm tắt Phát hiện điều tra (Executive Summary)

*   **Tên cuộc tấn công:** Coordinated APT Attack on host `SysClient0051`.
*   **Vết chân độc hại (Malicious Footprint):**
    *   **EntryPoint/Process:** Tiến trình `svchost.exe` bị chiếm quyền/giả lập.
    *   **Tạo tác mã độc (Malicious Artifacts):** Các file python biên dịch đáng ngờ gồm `api.pyc`, `alert.pyc` và thư viện nạp hệ thống độc hại `_win32sysloader.pyd`.
    *   **Máy chủ điều khiển (C2 Server):** IP ngoại vi `10.20.2.66`.
*   **Chuỗi hành vi nguy hiểm:**
    1.  Kẻ tấn công sử dụng tiến trình đặc quyền `svchost.exe` để dò quét hệ thống, đọc các file chứa thông tin nhạy cảm ở mốc **13:45**.
    2.  Nội trong 1 phút sau đó (**13:46**), tiến trình này lập tức thiết lập kết nối ra ngoài internet tới IP độc hại `10.20.2.66` để nhận lệnh (C2) và tải về thư viện nạp dll độc hại `_win32sysloader.pyd` nhằm duy trì quyền kiểm soát vĩnh viễn (Persistence) trên máy nạn nhân.

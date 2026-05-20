# OCR-APT: Hệ thống phát hiện và điều tra tấn công APT toàn diện

**OCR-APT** (Reconstructing APT Stories through Subgraph Anomaly Detection and LLMs) là một hệ thống tiên tiến kết hợp giữa Học sâu trên đồ thị (Graph Neural Networks - GNN) và Mô hình ngôn ngữ lớn (LLM). Hệ thống được thiết kế để giải quyết bài toán phát hiện các cuộc tấn công có chủ đích (Advanced Persistent Threats - APT) và tự động tạo ra các báo cáo điều tra dễ hiểu cho con người.
Công trình này được xuất bản tại hội nghị bảo mật danh giá ACM CCS 2025.

---

## 1. Bài toán và Mục tiêu của OCR-APT
Trong môi trường an ninh mạng hiện đại, các cuộc tấn công APT diễn ra trong thời gian dài và rất giỏi ẩn mình dưới lớp vỏ bọc của các tiến trình hệ thống hợp lệ.
- **Alert Fatigue (Quá tải cảnh báo):** Các hệ thống giám sát sinh ra hàng triệu dòng log thô rời rạc. Chuyên gia an ninh mạng bị quá tải trong việc xác định log nào là thực sự nguy hiểm.
- **Khó khăn trong điều tra:** Các dấu hiệu tấn công (IOCs) bị phân mảnh. Việc ghép nối chúng lại thành một "cốt truyện tấn công" (Attack Story) tốn rất nhiều thời gian và công sức.

**Mục tiêu của OCR-APT:** Xâu chuỗi các sự kiện rời rạc bằng Đồ thị, phát hiện các điểm dị thường bằng AI (GNN), và sau đó dùng LLM kết hợp RAG để tự động dịch các hành vi dị thường này thành một báo cáo tường minh.

---

## 2. Kiến trúc và Quy trình hoạt động (The Pipeline)

OCR-APT hoạt động theo một quy trình đường ống 5 bước khép kín (End-to-End Pipeline):

### Bước 1: Xây dựng Đồ thị Nguồn gốc (Provenance Graph)
- **Đầu vào:** Log kiểm toán hệ thống (Audit logs) dạng CSV chứa danh sách các hành động (Edges) và thuộc tính của thực thể (Nodes).
- **Chuyển đổi (RDF):** Script `transform_to_RDF.py` biến các dòng log thành các bộ ba (Subject - Predicate - Object). Ví dụ: `Process A` (Subject) -> `Read` (Predicate) -> `File B` (Object).
- **Lưu trữ:** Dữ liệu này được lưu trữ vào **GraphDB** với định dạng RDFS-Plus. GraphDB sử dụng SPARQL (`sparql_queries.py`) để thực hiện các truy vấn truy xuất ngữ cảnh một cách nhanh chóng.

### Bước 2: Mã hóa đặc trưng Đồ thị (Graph Encoding)
- Script `encode_to_PyG.py` lấy dữ liệu đồ thị, trích xuất đặc trưng của từng Node (dựa trên tên file, đường dẫn mạng, loại tiến trình...) và chuyển nó thành cấu trúc Tensor của thư viện **PyTorch Geometric (PyG)** để chuẩn bị cho quá trình huấn luyện AI.

### Bước 3: Phát hiện Thực thể Bất thường (Node Anomaly Detection)
- **Mô hình OCRGCN:** OCR-APT sử dụng mô hình GNN dạng One-class (tức là chỉ được huấn luyện trên dữ liệu bình thường - benign data). Quá trình này diễn ra tại `train_gnn_models.py`.
- Khi áp dụng vào dữ liệu thực tế, bất kỳ tiến trình (Process), tệp (File) hoặc địa chỉ IP nào có kết nối đồ thị/hành vi sai lệch khỏi khuôn mẫu bình thường sẽ bị dán nhãn là **Node bất thường**.

### Bước 4: Trích xuất Đồ thị con Bất thường (Subgraph Anomaly Detection)
- Chỉ phát hiện một tệp hay một IP độc hại là chưa đủ để nhìn thấy toàn cảnh.
- Script `detect_anomalous_subgraphs.py` lấy các Node bất thường làm trung tâm và mở rộng ra xung quanh (Expand 1-hop hoặc 2-hop).
- Hệ thống gom các Node và Edge liên quan lại thành các **Đồ thị con (Subgraphs)**, đại diện cho một chuỗi hành vi. Thuật toán sau đó đánh giá mức độ bất thường (Abnormality Level: Minor, Moderate, Critical) để loại bỏ các cảnh báo sai (False Positives) và chỉ giữ lại những Subgraph mang dấu hiệu tấn công rõ ràng.

### Bước 5: Điều tra bằng LLM và RAG (LLM Investigator & RAG System)
Đây là phần tinh túy nhất của OCR-APT, được thực thi qua `ocrapt_llm_investigator.py`:
1. **Dịch Đồ thị sang Văn bản:** Các Subgraph bất thường được chuyển đổi thành các đoạn văn mô tả sự kiện tự nhiên.
2. **Cơ chế RAG (Retrieval-Augmented Generation):**
   - **Indexing:** Sử dụng framework **LlamaIndex**, hệ thống cắt nhỏ văn bản đồ thị (`SemanticSplitter`) và nhúng (Embedding bằng OpenAI, Ollama, hoặc HuggingFace) vào cơ sở dữ liệu Vector (`VectorStoreIndex`).
   - **Retrieval & Context:** Khi LLM cần viết báo cáo, nó không cố gắng đọc lại toàn bộ hàng ngàn sự kiện. Hệ thống RAG (thông qua `chat_engine`) sẽ truy xuất (retrieve) đúng những đoạn thông tin có chứa các chỉ số thỏa hiệp (IOC) và nạp vào ngữ cảnh của LLM.
3. **Phân tích theo Giai đoạn APT:** LLM tự động phân tích các ngữ cảnh thu được để vạch ra các giai đoạn tấn công (Khởi tạo, Leo thang đặc quyền, Phát tán ngang, Đánh cắp dữ liệu...).
4. **Lọc "Ảo giác" (Hallucination Filtering):** Để LLM không bịa thông tin, hàm `detect_and_filter_hallucination` đối chiếu lại mọi IP, Process mà LLM sinh ra với cơ sở dữ liệu Graph gốc. Nếu không tồn tại, IOC đó sẽ bị loại bỏ.

---

## 3. Các Tập Dữ Liệu Được Đánh Giá (Datasets)
Hệ thống được thử nghiệm và đóng gói sẵn cho 3 bộ dataset tiêu chuẩn dò tìm tấn công lớn nhất hiện nay:
1. **DARPA TC3:** Gồm các máy tính `cadets`, `theia`, `trace`.
2. **DARPA OpTC (1-day):** Gồm các máy tính `SysClient0051`, `SysClient0501`, `SysClient0201`.
3. **NODLINK:** Dữ liệu mô phỏng thực tế `SimulatedUbuntu`, `SimulatedW10`, `SimulatedWS12`.
*(Toàn bộ dữ liệu thô và các model GNN huấn luyện sẵn đều đã được tác giả chia sẻ thông qua Zenodo).*

---

## 4. Tương thích Đa Nền Tảng (Chạy trên Windows)
OCR-APT có tính linh hoạt cao và không bị trói buộc vào hệ điều hành Linux:
- Giao diện thao tác bằng các file `.sh` (Shell Script) có thể chạy thẳng trên Windows thông qua **Git Bash**.
- Mã nguồn tính toán Python (`/src`) tương thích hoàn toàn trên môi trường Conda của Windows.
- **GraphDB Desktop** có phiên bản Native dành cho Windows, đảm nhiệm vai trò lưu trữ và xử lý truy vấn SPARQL ở `localhost:7200`.
- Tương thích tốt với các API đám mây (OpenAI GPT-4o) cũng như mô hình cục bộ (Local LLM qua Ollama).

Dựa vào nội dung từ 3 file tài liệu (README.md, Configure_GraphDB.md và datasets_Documentation.md), mình đã tổng hợp lại các bước hoàn chỉnh để bạn có thể setup và chạy repository OCR-APT này.

Hệ thống OCR-APT bao gồm nhiều script Python và Bash kết hợp với GraphDB và LLM. Dưới đây là hướng dẫn từng bước:

Bước 1: Cài đặt môi trường (Conda Environment)
Bạn cần tạo môi trường ảo Python 3.9 bằng Conda và cài đặt các thư viện cần thiết. Mở terminal, đi tới thư mục bash_src trong dự án và chạy:

bash
cd bash_src
conda create -n env-ocrapt python=3.9
conda activate env-ocrapt
bash create_env.sh
Bước 2: Cài đặt và cấu hình cơ sở dữ liệu GraphDB
Do OCR-APT dùng GNN kết hợp truy vấn đồ thị, bạn cần có GraphDB chứa dữ liệu đầu vào.

Tải và cài đặt GraphDB Desktop (phiên bản 11.0 hoặc 11.1).
Bạn có 2 cách để nạp dữ liệu vào GraphDB:
Cách nhanh nhất (theo README): Tải file GraphDB_repositories.tar.xz từ link Zenodo của tác giả. Giải nén và copy đè thư mục repositories vào đường dẫn lưu data của GraphDB (thường là <PATH_TO_GraphDB_INSTANCE>/.graphdb/data/).
Cách thủ công (theo Configure_GraphDB.md): Khởi động GraphDB Workbench tại http://localhost:7200/. Lần lượt tạo 3 repository với ID: darpa-tc3, darpa-optc-1day, và simulated-nodlink. Sau đó tải file loading_files.tar.xz, chép vào thư mục GraphDB/loading_files/ và import các file đồ thị (định dạng .ttl) vào từng repository tương ứng thông qua tính năng Import → Server files.
Bước 3: Cấu hình hệ thống (config.json)
Bạn cần tạo một file có tên config.json nằm ở thư mục gốc của dự án (cùng cấp với thư mục src, bash_src, v.v.). Nội dung file như sau (nhớ thay đổi <API_KEY> bằng khóa API NVIDIA của bạn):

json
{
  "repository_url_tc3": "http://localhost:7200/repositories/darpa-tc3",
  "repository_url_optc": "http://localhost:7200/repositories/darpa-optc-1day",
  "repository_url_nodlink": "http://localhost:7200/repositories/simulated-nodlink",
  "openai_api_key": "<API_KEY>",
  "nvidia_api_key": "<API_KEY>"
}
Bước 4: Tải Dataset và Models
Để chạy được mô hình, bạn hãy tải file dataset.tar.xz từ Zenodo dataset record. Sau khi tải, giải nén và đặt toàn bộ thư mục dataset này vào thư mục gốc của repository OCR-APT. Thư mục này chứa sẵn các log đã tiền xử lý, nhãn (ground truth) và cả các mô hình GNN đã được train sẵn.

Bước 5: Chạy hệ thống
Khi mọi thứ đã sẵn sàng, bạn mở terminal, đảm bảo môi trường Conda (env-ocrapt) đang được activate, đi vào thư mục bash_src và chạy theo 1 trong 2 cách:

Cách 1: Chỉ chạy quy trình phát hiện - Detection (Khuyên dùng trước tiên) Sẽ sử dụng trực tiếp các models đã pre-trained để phát hiện bất thường và sinh báo cáo:

bash
cd bash_src
bash ocrapt-detection.sh
Cách 2: Chạy toàn bộ luồng hệ thống (Full pipeline) Hệ thống sẽ chạy mọi thứ từ đầu: tiền xử lý, huấn luyện lại các mô hình GNN, tìm kiếm và tạo báo cáo LLM (sẽ tốn nhiều thời gian hơn).

bash
cd bash_src
bash ocrapt-full-system-pipeline.sh
🔍 Xem kết quả ở đâu?
Theo như file datasets_Documentation.md và README.md, kết quả cuối cùng của quá trình chạy sẽ được lưu tại thư mục /logs/<TÊN_HOST>/Full_Script_Test/. Bạn sẽ thấy 3 file text chính:

DetectAnomalousNodes_*.txt: Thống kê các node (thực thể) bất thường.
DetectAnomalousSubgraphs_*.txt: Kết quả đánh giá trên các sub-graph chứa dấu hiệu của cuộc tấn công.
llm_investigator_output_*.txt: Các báo cáo điều tra về cuộc tấn công (Attack Reports) được biên soạn dưới dạng ngôn ngữ tự nhiên bởi LLM.


Sau khi cài xong, bạn hãy bật GraphDB và chạy lại lệnh bash ocrapt-detection.sh, nhớ nhập experiment là Full_Script_Test là sẽ chạy mượt mà ngay!


Nếu bạn chỉ muốn xem thử hệ thống hoạt động như thế nào, hãy thử với bộ dataset nhỏ gọn hơn như nodlink hoặc optc (với host SimulatedUbuntu hoặc SysClient0051). Các bộ dữ liệu này nhẹ hơn rất nhiều và thường không bị tràn RAM.

Nhập: dataset optc, host SysClient0051, exp name Full_Script_Test, runs 1, detect GNN: n, generate LLM: y, model y, exp anomalous: Full_Script_Test, load indexed: n, LLM exp: demollm1).

Báo cáo tổng hợp cuối cùng không lỗi chắc chắn sẽ được lưu thành công tại: 📁 dataset/darpa_optc/SysClient0051/experiments/LLM_investigator_reports/demollm1/
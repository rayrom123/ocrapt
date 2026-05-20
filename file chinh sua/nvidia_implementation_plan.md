# Kế hoạch Thay thế OpenAI API Key bằng NVIDIA API Key

Báo cáo này tổng hợp các đoạn mã xử lý `openai_api_key` hiện tại và đề xuất phương án thay thế bằng `nvidia_api_key`.

## Tổng hợp các phần xử lý OpenAI Key hiện tại

OpenAI API key hiện tại được cấu hình và sử dụng chủ yếu trong file mã nguồn `src/ocrapt_llm_investigator.py` và các file cấu hình.

### 1. File cấu hình: `config.json` & `config_sample.json`
- Có chứa trường `openai_api_key`:
  ```json
  {
    "openai_api_key": "<API_KEY>"
  }
  ```

### 2. Khai báo thư viện trong `src/ocrapt_llm_investigator.py`
- Import các module từ thư viện `llama_index`:
  ```python
  import openai
  from openai import api_key
  from llama_index.llms.openai import OpenAI
  from llama_index.embeddings.openai import OpenAIEmbedding
  ```

### 3. Thiết lập LLM model (Dòng 134-135 trong `src/ocrapt_llm_investigator.py`)
- Nếu `llm_model_source` là `openai`, hệ thống sẽ sử dụng key từ config:
  ```python
  if args.llm_model_source == "openai":
      llm = OpenAI(model=args.llm_model, temperature=0, seed=seed, timeout=200,api_key=config["openai_api_key"])
  ```

### 4. Thiết lập Embedding model (Dòng 145-148 trong `src/ocrapt_llm_investigator.py`)
- Tương tự cho mô hình embedding, key được cấu hình thành biến môi trường và nạp vào model:
  ```python
  if args.llm_embedding_model_source == "openai":
      os.environ["OPENAI_API_KEY"] = config["openai_api_key"]
      api_key = os.environ["OPENAI_API_KEY"]
      embed_model = OpenAIEmbedding(model=args.llm_embedding_model,api_key=config["openai_api_key"], timeout=200)
  ```

---

## Đánh giá tính khả thi và Kế hoạch thay thế

Việc thay thế sang sử dụng **NVIDIA API Key** (thông qua NVIDIA NIM) là **hoàn toàn khả thi** và khá đơn giản. Chúng ta có 2 phương án tiếp cận:

### Phương án 1: Sử dụng tích hợp chính thức của LlamaIndex (Khuyến nghị)
NVIDIA có cung cấp thư viện tích hợp sẵn với `llama_index`.
1. **Cài đặt thư viện mới:** 
   Chạy lệnh `pip install llama-index-llms-nvidia llama-index-embeddings-nvidia`.
2. **Cập nhật cấu hình:**
   Đổi tên key thành `nvidia_api_key` hoặc thêm trường `nvidia_api_key` trong `config.json`.
3. **Cập nhật mã nguồn (`ocrapt_llm_investigator.py`):**
   - Thêm tuỳ chọn `--llm-model-source nvidia`.
   - Import class mới: `from llama_index.llms.nvidia import NVIDIA` và `from llama_index.embeddings.nvidia import NVIDIAEmbedding`.
   - Viết thêm khối điều kiện `elif args.llm_model_source == "nvidia":` để khởi tạo `NVIDIA(model=args.llm_model, api_key=config["nvidia_api_key"])`.

### Phương án 2: Tận dụng tính tương thích với OpenAI API (Không cần cài thêm thư viện)
Các endpoint của NVIDIA NIM hỗ trợ giao thức của OpenAI, nên chúng ta có thể tiếp tục sử dụng class `OpenAI` của LlamaIndex nhưng thay đổi `api_base`.
1. **Cập nhật cấu hình:** Đổi `openai_api_key` thành `nvidia_api_key` trong `config.json` (nếu muốn triệt để).
2. **Cập nhật mã nguồn:**
   Thêm lựa chọn "nvidia", sử dụng đoạn code khởi tạo `OpenAI`, nhưng truyền thêm thông số `api_base` trỏ tới NVIDIA NIM:
   ```python
   llm = OpenAI(model=args.llm_model, api_key=config["nvidia_api_key"], api_base="https://integrate.api.nvidia.com/v1", ...)
   ```

## User Review Required

> [!IMPORTANT]
> - Bạn có muốn tôi tiến hành thực thi thay đổi này trên mã nguồn không?
> - Nếu có, bạn muốn sử dụng **Phương án 1** (Cài module chính thức của Nvidia) hay **Phương án 2** (Đổi base URL, dùng lại module OpenAI)?
> - Lưu ý: Bạn sẽ cần chạy lệnh với tên model mới tương ứng của NVIDIA (ví dụ đổi từ `gpt-4o-mini` thành `meta/llama-3.1-8b-instruct`). Bạn có muốn tôi đặt NVIDIA làm giá trị mặc định cho mã nguồn luôn không?

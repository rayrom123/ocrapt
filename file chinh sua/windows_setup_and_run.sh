#!/bin/bash
# Script tự động setup và chạy OCR-APT trên Windows thông qua Git Bash

echo "======================================================="
echo "      CÔNG CỤ CÀI ĐẶT & CHẠY OCR-APT TRÊN WINDOWS      "
echo "======================================================="

# Kiểm tra Conda
if ! command -v conda &> /dev/null
then
    echo "LỖI: Không tìm thấy lệnh 'conda'. Vui lòng cài đặt Anaconda hoặc Miniconda trên Windows và đảm bảo đã thêm vào biến môi trường PATH."
    exit 1
fi

echo "[1/3] Khởi tạo môi trường Conda..."
# Kích hoạt conda trong bash script
source $(conda info --base)/etc/profile.d/conda.sh

# Tạo môi trường nếu chưa có
if ! conda info --envs | grep -q "env-ocrapt"; then
    echo "Đang tạo môi trường 'env-ocrapt'..."
    conda create -n env-ocrapt python=3.9 -y
else
    echo "Môi trường 'env-ocrapt' đã tồn tại. Bỏ qua bước tạo mới."
fi

# Activate môi trường
echo "Kích hoạt môi trường env-ocrapt..."
conda activate env-ocrapt

# Cài đặt thư viện
echo "Đang cài đặt các gói phụ thuộc..."
cd bash_src
bash create_env.sh

echo ""
echo "[2/3] Kiểm tra GraphDB và Cấu hình..."
echo "======================================================="
echo "⚠️ LƯU Ý QUAN TRỌNG TRƯỚC KHI TIẾP TỤC:"
echo "1. Bạn phải cài GraphDB Desktop (.exe) và đang mở nó (chạy ở localhost:7200)."
echo "2. Bạn đã tải và đặt thư mục 'dataset' ở thư mục gốc."
echo "3. Bạn ĐÃ TẠO file 'config.json' ở thư mục gốc."
echo "======================================================="
read -p "Nhấn [Enter] nếu bạn đã chuẩn bị xong, hoặc [Ctrl+C] để thoát và chuẩn bị..."

echo ""
echo "[3/3] Chạy hệ thống OCR-APT..."
echo "Bắt đầu chạy kịch bản phát hiện (ocrapt-detection.sh)..."
bash ocrapt-detection.sh

echo ""
echo "======================================================="
echo "✅ HOÀN THÀNH KỊCH BẢN!"
echo "Kiểm tra kết quả trong thư mục /logs/"
echo "======================================================="

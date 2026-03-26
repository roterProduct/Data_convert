# Data Convert - Vietnam Administrative Units

Chuyển đổi dữ liệu hành chính Việt Nam từ **3 cấp** (Tỉnh, Huyện/Quận, Xã/Phường) thành **2 cấp** dựa trên chuẩn 2025 của Chính phủ Việt Nam.

## ✨ Tính năng

- ✅ Chuẩn hóa dữ liệu hành chính Việt Nam
- ✅ Chuyển đổi từ 63 tỉnh-thành (legacy) → 34 tỉnh-thành (2025)
- ✅ Hỗ trợ CSV input/output
- ✅ Dễ dàng tích hợp với pandas pipeline

## 🛠️ Setup

### Yêu cầu
- Python 3.8+
- Git

### Cài đặt

```bash
# Clone repo
git clone https://github.com/your-username/data-convert.git
cd data-convert

# Tạo virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# hoặc: .venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -e vietnamadminunits
pip install pandas
```

## 📖 Sử dụng

### Chuyển đổi file CSV

```bash
python3 convert_vietnam_admin_3_to_2_level.py \
  --input your_data.csv \
  --output result.csv \
  --province province_col \
  --district district_col \
  --ward ward_col
```

### Ví dụ

Input file (`data.csv`):
```csv
province,district,ward
Tỉnh Lào Cai,Huyện Bảo Yên,Thị trấn Phố Ràng
```

Command:
```bash
python3 convert_vietnam_admin_3_to_2_level.py \
  --input data.csv \
  --output result.csv
```

Output file (`result.csv`):
```csv
province,district,ward,std_province,std_ward,std_district
Tỉnh Lào Cai,Huyện Bảo Yên,Thị trấn Phố Ràng,Lào Cai,Bảo Yên,Bảo Yên
```

## 📁 Cấu trúc dự án

```
data-convert/
├── convert_vietnam_admin_3_to_2_level.py  # Script chuyển đổi chính
├── vietnamadminunits/                     # Thư viện vietnamadminunits
│   ├── data/processed/                    # Dữ liệu đã xử lý (CSV)
│   └── vietnamadminunits/                 # Core package
├── .venv/                                 # Virtual environment
├── test_address.csv                       # File test mẫu
└── README.md                              # Tài liệu này
```

## 📚 Tài liệu

- [vietnamadminunits GitHub](https://github.com/tranngocminhhieu/vietnamadminunits)
- [Dữ liệu hành chính Việt Nam](data/processed/)

## 📝 License

MIT License - Xem file LICENSE để chi tiết.

## 🤝 Đóng góp

Hoan nghênh pull requests! Vui lòng:
1. Fork project
2. Tạo branch feature (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

**Tác giả**: Le Thanh Tung
# Data_convert

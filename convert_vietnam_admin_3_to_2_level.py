#!/usr/bin/env python3
"""Convert 3-level Vietnam admin data to 2-level using vietnamadminunits."""

import argparse
import sys
from pathlib import Path

# Force import from nested package path if folder name collision exists
pkg_dir = Path(__file__).resolve().parent / 'vietnamadminunits'
if pkg_dir.exists():
    sys.path.insert(0, str(pkg_dir))

import pandas as pd
from vietnamadminunits import parse_address, convert_address, ParseMode, ConvertMode


def normalize_legacy_to_2level(df, province_col='province', district_col='district', ward_col='ward', out_prefix='std_'):
    """From legacy 3 cấp (tỉnh, huyện/quận, xã/phường) -> chuẩn 2 cấp (tỉnh, huyện/quận)."""
    df = df.copy()

    if province_col not in df.columns or district_col not in df.columns or ward_col not in df.columns:
        raise ValueError('Cần có cột province, district và ward trong file đầu vào')

    # Nối chuỗi chuẩn (đã đầy đủ 3 cấp) để parse và convert chung
    df['_input_address'] = (
        df[ward_col].fillna('') + ', ' +
        df[district_col].fillna('') + ', ' +
        df[province_col].fillna('')
    )

    # Chuyển sang 2025 (34 tỉnh) + parse
    def convert_keep_dist(addr):
        try:
            unit = convert_address(addr, mode=ConvertMode.CONVERT_2025)
        except Exception:
            unit = None

        if unit is None:
            return pd.Series([None, None, None, None])  # (new_province, new_ward, old_province, old_district)

        # Lấy tỉnh mới (34 tỉnh) và ward mới. Cần xử lý district 2 cấp bằng cách dùng old district (63) hoặc ward->province
        new_province = unit.short_province or unit.province
        new_ward = unit.short_ward or unit.ward

        old_province = getattr(unit.OldAdminUnit, 'short_province', None) if hasattr(unit, 'OldAdminUnit') else None
        old_district = getattr(unit.OldAdminUnit, 'short_district', None) if hasattr(unit, 'OldAdminUnit') else None

        return pd.Series([new_province, new_ward, old_province, old_district])

    df[[f'{out_prefix}province', f'{out_prefix}ward', 'legacy_province', 'legacy_district']] = (
        df['_input_address'].apply(convert_keep_dist)
    )

    # 2 cấp: chọn province + district từ dữ liệu legacy (hoặc có thể parse từ ward nếu muốn)
    # Ở 2025 repo chỉ cung cấp province + ward; do đó giữ district legacy để biểu diễn cấp 2
    df[f'{out_prefix}district'] = df['legacy_district']

    # Xoá trường tạm
    df.drop(columns=['_input_address', 'legacy_province', 'legacy_district'], inplace=True)

    return df


def main():
    parser = argparse.ArgumentParser(description='Convert 3-level Vietnamese admin CSV to 2-level.')
    parser.add_argument('--input', required=True, help='Input CSV path (3 cấp columns).')
    parser.add_argument('--output', required=True, help='Output CSV path (2 cấp).')
    parser.add_argument('--province', default='province', help='Tên cột province / tỉnh (mặc định province).')
    parser.add_argument('--district', default='district', help='Tên cột district / huyện/quận (mặc định district).')
    parser.add_argument('--ward', default='ward', help='Tên cột ward / xã/phường (mặc định ward).')
    parser.add_argument('--prefix', default='std_', help='Prefix cho cột chuẩn hóa mới (mặc định std_).')
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    output_df = normalize_legacy_to_2level(df, args.province, args.district, args.ward, args.prefix)
    output_df.to_csv(args.output, index=False)
    print('Hoàn tất chuyển đổi. File lưu:', args.output)


if __name__ == '__main__':
    main()

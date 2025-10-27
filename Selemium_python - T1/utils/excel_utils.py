from openpyxl import load_workbook

def read_test_data(file_path, sheet_name):
    wb = load_workbook(file_path)
    sheet = wb[sheet_name]
    data, ids, rows = [], [], []
    header = [cell.value if cell.value else "" for cell in sheet[1]]
    header_lower = [str(h).strip().lower() for h in header]
    if "ketquamongdoi" not in header_lower:
        raise ValueError(f"Sheet {sheet_name} không có cột 'KetQuaMongDoi'")
    expected_index = header_lower.index("ketquamongdoi")  # 0-based index
    # -- Duyệt từng dòng dữ liệu ---
    for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
        if not row[0]:  # bỏ qua dòng trống
            continue
        tc = str(row[0]).strip().upper()
        row_values = list(row)
        # Lấy input: từ sau TC đến trước KetQuaMongDoi
        inputs = row_values[1:expected_index]
        expected = row_values[expected_index]
        data.append(tuple(inputs + [expected, i]))
        ids.append(tc)
        rows.append(i)
    wb.close()
    return data, ids, rows
def write_results_inline(file_path, sheet_name, results):
    wb = load_workbook(file_path)
    sheet = wb[sheet_name]
    header = [str(cell.value).strip() if cell.value else "" for cell in sheet[1]]
    header_lower = [h.lower() for h in header]
    if "ketquamongdoi" not in header_lower:
        raise ValueError(f"Sheet {sheet_name} không có cột 'KetQuaMongDoi'")
    col_expected = header_lower.index("ketquamongdoi") + 1
    col_actual   = col_expected + 1
    col_status   = col_expected + 2
    col_image    = col_expected + 3
    # --- Tạo header nếu chưa có ---
    if not sheet.cell(row=1, column=col_actual).value:
        sheet.cell(row=1, column=col_actual, value="KetQuaThucTe")
    if not sheet.cell(row=1, column=col_status).value:
        sheet.cell(row=1, column=col_status, value="TrangThai")
    if not sheet.cell(row=1, column=col_image).value:
        sheet.cell(row=1, column=col_image, value="AnhChup")
    # --- Ghi dữ liệu ---
    for result in results:
        # Cho phép kết quả có thêm phần tử (extra)
        row_index, actual, status, screenshot, *_ = result
        tc = sheet.cell(row=row_index, column=1).value or "N/A"
        print(f"Row {row_index} | TC={tc} | Actual={actual} | Status={status} | Screenshot={screenshot}")
        sheet.cell(row=row_index, column=col_actual, value=actual)
        sheet.cell(row=row_index, column=col_status, value=status)
        sheet.cell(row=row_index, column=col_image, value=screenshot)
    wb.save(file_path)
    wb.close()
    print(f"Đã ghi {len(results)} dòng kết quả vào sheet '{sheet_name}' trong file: {file_path}")

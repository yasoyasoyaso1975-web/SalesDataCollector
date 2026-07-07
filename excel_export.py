from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
import os


def save_excel(results, city, district, activity):

    if not os.path.exists("data"):
        os.makedirs("data")

    wb = Workbook()
    ws = wb.active

    ws.title = district

    headers = [
        "الكود",
        "اسم العميل",
        "التصنيف",
        "المدينة",
        "الحي",
        "الشارع",
        "الهاتف",
        "خط العرض",
        "خط الطول"
    ]

    for col, h in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col)
        cell.value = h
        cell.font = Font(bold=True)
        cell.fill = PatternFill(
            fill_type="solid",
            start_color="4F81BD",
            end_color="4F81BD"
        )

    for i, item in enumerate(results, start=2):

        code = f"DMM-{district[:3]}-{i-1:04d}"

        ws.cell(i, 1).value = code
        ws.cell(i, 2).value = item.get("name", "")
        ws.cell(i, 3).value = activity
        ws.cell(i, 4).value = city
        ws.cell(i, 5).value = district
        ws.cell(i, 6).value = item.get("street", "")
        ws.cell(i, 7).value = item.get("phone", "")
        ws.cell(i, 8).value = item.get("lat", "")
        ws.cell(i, 9).value = item.get("lon", "")

    for column in range(1, 10):
        ws.column_dimensions[get_column_letter(column)].width = 25

    filename = f"data/{district}.xlsx"

    wb.save(filename)

    return filename
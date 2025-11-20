
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from datetime import datetime
import os
from .test_runner import run_test_scripts, save_logs

def run_tests_and_generate_report():
    # Run all test scripts and get results
    test_results = run_test_scripts()
    # Save logs
    save_logs(test_results)
    # Generate Excel report
    generate_excel_report(test_results)
    print("\n🎉 All tests executed, logs and Excel report generated.")

def generate_excel_report(test_results, output_path="reports/final_test_report.xlsx"):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Test Results"

    headers = [
        "Test ID", "Module", "Description", "Steps", "Data Input",
        "Expected Result", "Actual Result", "Status", "Feedback", "Screenshot"
    ]
    ws.append(headers)

    # Styling
    header_fill = PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
    border = Border(left=Side(style='thin'), right=Side(style='thin'),
                    top=Side(style='thin'), bottom=Side(style='thin'))

    for col in ws.iter_cols(min_row=1, max_row=1, min_col=1, max_col=len(headers)):
        for cell in col:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal='center')
            cell.fill = header_fill
            cell.border = border

    # Append test results
    for result in test_results:
        ws.append([
            result.get("test_id", "{Test}"),
            result.get("module", ""),
            result.get("description", ""),
            result.get("steps", ""),
            result.get("data_input", ""),
            result.get("expected_result", ""),
            result.get("actual_result", ""),
            result.get("status", ""),
            result.get("feedback", ""),
            result.get("screenshot_path", "")
        ])

    # Auto-adjust column widths
    for column_cells in ws.columns:
        max_length = max(len(str(cell.value or "")) for cell in column_cells)
        adjusted_width = max_length + 4
        ws.column_dimensions[column_cells[0].column_letter].width = adjusted_width

    # Save the report
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)
    print(f"✅ Report saved at: {output_path}")


# # If you want to run everything from this file directly
# if __name__ == "__main__":
#     run_tests_and_generate_report()



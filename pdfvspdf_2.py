from pathlib import Path
import logging

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    from PyPDF2 import PdfReader, PdfWriter

# 設定日誌以利追蹤執行狀況
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def insert_pdf_at_page(source_path: str, insert_path: str, output_path: str, insert_after: int) -> bool:
    """
    將一份 PDF 插入到另一份 PDF 的指定頁數之後。
    
    :param source_path: 主要 PDF 檔案路徑
    :param insert_path: 要插入的 PDF 檔案路徑
    :param output_path: 輸出後的 PDF 檔案路徑
    :param insert_after: 在第幾頁之後插入 (1-indexed，例如輸入 9 代表插在第 9 頁後面)
    :return: 成功回傳 True，失敗回傳 False
    """
    src_file = Path(source_path)
    insert_file = Path(insert_path)
    out_file = Path(output_path)

    # 1. 檢查檔案是否存在 (防呆機制)
    if not src_file.exists():
        logging.error(f"找不到來源檔案: {src_file}")
        return False
    if not insert_file.exists():
        logging.error(f"找不到要插入的檔案: {insert_file}")
        return False

    try:
        schedule_reader = PdfReader(str(src_file))
        insert_reader = PdfReader(str(insert_file))
        writer = PdfWriter()

        total_pages = len(schedule_reader.pages)
        
        # 確保指定的頁數不會超出範圍
        insert_index = min(insert_after, total_pages)

        # 2. 加入主要 PDF 的前半段
        for i in range(insert_index):
            writer.add_page(schedule_reader.pages[i])
            
        # 3. 插入新的 PDF
        for p in insert_reader.pages:
            writer.add_page(p)

        # 4. 加入主要 PDF 的後半段
        for i in range(insert_index, total_pages):
            writer.add_page(schedule_reader.pages[i])

        # 5. 輸出檔案
        with open(out_file, "wb") as f:
            writer.write(f)

        logging.info(f"合併成功！檔案已儲存至: {out_file}")
        return True

    except Exception as e:
        logging.error(f"合併 PDF 時發生錯誤: {e}")
        return False

# ====== 實際執行範例 ======
if __name__ == "__main__":
    src_doc = "1.學經歷_李芳珊_1150526.pdf"
    insert_doc = "疾病分類師證書_1161231-1.pdf"
    final_doc = "1.學經歷_李芳珊_1150529.pdf"
    
    # 呼叫函式並在第 9 頁後插入
    insert_pdf_at_page(src_doc, insert_doc, final_doc, insert_after=9)
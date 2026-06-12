import os
from pathlib import Path

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    print("【系統提示】偵測到未安裝 pypdf 套件，正在嘗試說明或安裝...")
    raise ImportError("請先執行 'uv add pypdf' 或 'pip install pypdf' 安裝必要套件。")

def extract_pdf_pages(input_pdf_path: str | Path, start_page: int = 24, end_page: int = 56, overwrite: bool = False) -> bool:
    """
    擷取指定 PDF 檔案的特定頁面範圍（包含 start_page 與 end_page）。
    
    Args:
        input_pdf_path (str | Path): 要處理的 PDF 檔案路徑
        start_page (int): 起始頁碼（從 1 開始計算，例如輸入 24 代表第 24 頁）
        end_page (int): 結束頁碼（從 1 開始計算，例如輸入 56 代表第 56 頁）
        overwrite (bool): 是否直接覆蓋原檔案。若為 False，則會另存為 '_extracted.pdf'
        
    Returns:
        bool: 處理成功返回 True，失敗返回 False
    """
    input_path = Path(input_pdf_path)
    
    # 檢查檔案是否存在
    if not input_path.exists():
        print(f"❌ 錯誤：找不到檔案 {input_path}")
        return False
        
    print(f"⏳ 正在處理: {input_path.name} ...")
    
    try:
        reader = PdfReader(input_path)
        writer = PdfWriter()
        
        total_pages = len(reader.pages)
        print(f"   📊 原始頁數: {total_pages} 頁")
        
        # 檢查頁碼範圍是否合理
        if start_page < 1 or end_page > total_pages or start_page > end_page:
            print(f"   ⚠️ 警告: 頁碼範圍設定錯誤或超出範圍（設定值: {start_page}~{end_page}，實際總頁數: {total_pages} 頁）")
            return False
            
        # 擷取指定範圍的頁面 (1-based 轉 0-based)
        # start_page - 1 到 end_page 之間（包含 start_page 與 end_page）
        for page_num in range(start_page - 1, end_page):
            writer.add_page(reader.pages[page_num])
            
        if overwrite:
            # 安全寫入機制：先寫入暫存檔，成功後再覆蓋原檔
            temp_output_path = input_path.with_suffix('.tmp.pdf')
            with open(temp_output_path, "wb") as f_out:
                writer.write(f_out)
            
            # 關閉檔案後，移除舊檔，將暫存檔更名為原檔名
            os.remove(input_path)
            os.rename(temp_output_path, input_path)
            print(f"   成功：已覆蓋原檔，擷取第 {start_page} 頁至第 {end_page} 頁！新檔案頁數: {len(writer.pages)} 頁")
        else:
            # 另存新檔，檔名加上 _extracted
            output_path = input_path.parent / f"{input_path.stem}_extracted{input_path.suffix}"
            with open(output_path, "wb") as f_out:
                writer.write(f_out)
            print(f"   成功：已另存新檔 {output_path.name}，擷取第 {start_page} 頁至第 {end_page} 頁！新檔案頁數: {len(writer.pages)} 頁")
            
        return True
        
    except Exception as e:
        print(f"❌ 處理過程中發生非預期錯誤: {str(e)}")
        if overwrite and 'temp_output_path' in locals() and temp_output_path.exists():
            os.remove(temp_output_path)
        return False

# ==============================================================================
# 主程式執行區塊（Main）
# ==============================================================================
if __name__ == "__main__":
    print("="*50)
    print(" PDF 自動化工具 - 特定頁面擷取程式 (擷取第 24 至 56 頁) ")
    print("="*50)
    
    # 1. 指定你要處理的檔案路徑（使用 r"" 避免 Windows 反斜線轉義問題）
    target_pdf = Path(r"d:\常用\活動手冊-0604 - p24-p56.pdf")
    
    # 2. 執行擷取功能（設定另存新檔，並明確指定 24 到 56 頁）
    success = extract_pdf_pages(
        input_pdf_path=target_pdf, 
        start_page=24, 
        end_page=56, 
        overwrite=False
    )
    
    # 3. 執行結果回報
    if success:
        print("\n🎉 程式執行成功！請至原資料夾查看生成的檔案。")
    else:
        print("\n❌ 程式執行失敗，請檢查上方錯誤提示。")
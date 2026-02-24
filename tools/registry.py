from tools.readers.text_reader import TextReader
# from tools.readers.pdf_reader import PDFReader
# from tools.readers.image_reader import ImageReader
# from tools.readers.excel_reader import ExcelReader
# from tools.readers.html_reader import HTMLReader
# from tools.readers.zip_reader import ZipReader

READER_REGISTRY = {
     "text": TextReader(),
#     "pdf": PDFReader(),
#     "image": ImageReader(),
#     "excel": ExcelReader(),
#     "html": HTMLReader(),
#     "zip": ZipReader(),
}

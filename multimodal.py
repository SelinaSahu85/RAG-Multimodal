from paddleocr import PaddleOCR
 
ocr = PaddleOCR(use_angle_cls=True, lang='en')
 
def ocr_image(image):
    result = ocr.ocr(image)
 
    text = ""
    for line in result:
        for word in line:
            text += word[1][0] + " "
 
    return text.strip()
 
 
def process_image_bytes(image_bytes):
    return ocr_image(image_bytes)
 
 
def process_page_image(pil_image):
    import numpy as np
    image_np = np.array(pil_image)
    return ocr_image(image_np)
 
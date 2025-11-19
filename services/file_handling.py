import logging
import os

logger = logging.getLogger(__name__)

def _get_part_text(text: str, start: int, page_size: int) -> tuple[str, int]:
    
    punctuation = ',.!:;?'
    
    end = min(start + page_size, len(text))
    candidate = text[start:end]
    
    # Если мы не в конце текста и можем найти подходящее место для обрезки
    if end < len(text):
        # Ищем последний знак препинания, который НЕ является частью последовательности
        for i in range(len(candidate) - 1, -1, -1):
            if candidate[i] in punctuation:
                # Проверяем, что это не часть последовательности знаков препинания
                if (i + 1 < len(candidate) and candidate[i+1] in punctuation) or \
                   (i >= 1 and candidate[i-1] in punctuation):
                    continue
                # Нашли подходящий знак препинания
                return candidate[:i+1], i+1
    
    return candidate, len(candidate)

# Дополните эту функцию, согласно условию задачи
def prepare_book(path: str, page_size: int = 500) -> dict[int, str]:
    with open(path, encoding='utf-8') as file:
        text = file.read()
    book = {}
    start = 0
    page_num = 1
    while start < len(text):
        page = _get_part_text(text, start, page_size)
        book[page_num] = page[0].lstrip()
        start += page[1]
        page_num += 1
    return book
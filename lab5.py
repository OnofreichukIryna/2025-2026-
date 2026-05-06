import sys
import io
import gzip
import lzma
import bz2
import random
import string

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def generate_test_data(size=600_000):
    """Генерує три типи масивів даних заданого розміру."""
    
    letters = list(string.ascii_lowercase + " .,")
    freqs = [12, 2, 4, 6, 15, 3, 3, 4, 8, 1, 1, 5, 3, 8, 9, 3, 1, 7, 7, 10, 4, 2, 2, 1, 2, 1, 25, 2, 1]
    text_data = ''.join(random.choices(letters, weights=freqs, k=size)).encode('utf-8')

    rand_data = random.randbytes(size)

    base_pattern = b"Sequence_A_1029384756_rep_!"
    repeats = (size // len(base_pattern)) + 1
    pattern_data = (base_pattern * repeats)[:size]

    return {
        "Текст": text_data,
        "Випадкові": rand_data,
        "Шаблонні": pattern_data
    }

def run_compression_tests():
    """Стискає дані різними алгоритмами та виводить метрики."""
    data_files = generate_test_data()
    
    compressors = {
        "GZIP": gzip.compress,
        "BZIP2": bz2.compress,
        "XZ": lzma.compress
    }

    print("-" * 90)
    print(f"| {'Тип файлу':<12} | {'Алгоритм':<8} | {'Початковий (Б)':<15} | {'Стиснений (Б)':<15} | {'C':<8} | {'K (%)':<9} |")
    print("-" * 90)

    for f_name, content in data_files.items():
        orig_size = len(content)
        for alg_name, comp_method in compressors.items():
            compressed = comp_method(content)
            comp_size = len(compressed)
            
            c_ratio = comp_size / orig_size
            k_percent = (1 - c_ratio) * 100
            
            print(f"| {f_name:<12} | {alg_name:<8} | {orig_size:<15} | {comp_size:<15} | {c_ratio:<8.4f} | {k_percent:>8.2f}% |")
        print("-" * 90)

if __name__ == "__main__":
    run_compression_tests()
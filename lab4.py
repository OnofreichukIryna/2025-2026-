import sys
import io
import math
import heapq

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class HuffmanTree:
    def __init__(self, char=None, freq=0, left_branch=None, right_branch=None):
        self.char = char
        self.freq = freq
        self.left_branch = left_branch
        self.right_branch = right_branch

    def __lt__(self, other_node):
        return self.freq < other_node.freq

def create_huffman_tree(probability_dict):
    priority_queue = [HuffmanTree(char=s, freq=p) for s, p in probability_dict.items() if p > 0]
    heapq.heapify(priority_queue)
    
    while len(priority_queue) > 1:
        left_node = heapq.heappop(priority_queue)
        right_node = heapq.heappop(priority_queue)
        parent_node = HuffmanTree(freq=left_node.freq + right_node.freq, 
                                  left_branch=left_node, 
                                  right_branch=right_node)
        heapq.heappush(priority_queue, parent_node)
        
    return priority_queue[0]

def generate_prefix_codes(node, current_prefix="", result_codes=None):
    if result_codes is None:
        result_codes = {}
        
    if node.char is not None:
        result_codes[node.char] = current_prefix
    else:
        generate_prefix_codes(node.left_branch, current_prefix + "0", result_codes)
        generate_prefix_codes(node.right_branch, current_prefix + "1", result_codes)
        
    return result_codes

def get_entropy(probability_dict):
    return -sum(p * math.log2(p) for p in probability_dict.values() if p > 0)

def get_average_length(probability_dict, codes_dict):
    return sum(probability_dict[char] * len(codes_dict[char]) for char in probability_dict)

# --- Підготовка даних (Джерела) ---
test_sources = {
    'Текст (Природний)': {'A': 0.40, 'B': 0.25, 'C': 0.15, 'D': 0.10, 'E': 0.10},
    'Текст (Випадковий)': {'A': 0.25, 'B': 0.25, 'C': 0.25, 'D': 0.25},
    'Модель Маркова': {'A': 0.64, 'B': 0.22, 'C': 0.07, 'D': 0.07},
    'Екстремальний перекіс': {'A': 0.70, 'B': 0.10, 'C': 0.10, 'D': 0.10}
}

# --- Вивід результатів у вигляді зміненої таблиці ---
print("+" + "-"*29 + "+" + "-"*8 + "+" + "-"*8 + "+" + "-"*9 + "+" + "-"*9 + "+")
print(f"| {'Тип джерела':<27} | {'H':<6} | {'L':<6} | {'η (%)':<7} | {'R (%)':<7} |")
print("+" + "-"*29 + "+" + "-"*8 + "+" + "-"*8 + "+" + "-"*9 + "+" + "-"*9 + "+")

for source_name, prob_data in test_sources.items():
    huffman_root = create_huffman_tree(prob_data)
    final_codes = generate_prefix_codes(huffman_root)
    
    entropy_val = get_entropy(prob_data)
    avg_len_val = get_average_length(prob_data, final_codes)
    
    efficiency = (entropy_val / avg_len_val) * 100
    redundancy = (1 - (entropy_val / avg_len_val)) * 100
    
    print(f"| {source_name:<27} | {entropy_val:.4f} | {avg_len_val:.4f} | {efficiency:>6.2f}% | {redundancy:>6.2f}% |")

print("+" + "-"*29 + "+" + "-"*8 + "+" + "-"*8 + "+" + "-"*9 + "+" + "-"*9 + "+")

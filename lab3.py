import sys
import io
import collections
import math
import heapq
import random

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class Node:
    def __init__(self, symbol=None, prob=0, left=None, right=None):
        self.symbol = symbol
        self.prob = prob
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.prob < other.prob

def get_probabilities(text):
    frequencies = collections.Counter(text)
    total = len(text)
    return {char: count / total for char, count in frequencies.items()}

def build_huffman_tree(probabilities):
    heap = [Node(symbol=s, prob=p) for s, p in probabilities.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(prob=left.prob + right.prob, left=left, right=right)
        heapq.heappush(heap, merged)

    return heap[0]

def generate_codes(node, prefix="", codebook=None):
    if codebook is None:
        codebook = {}
    if node.symbol is not None:
        codebook[node.symbol] = prefix
    else:
        generate_codes(node.left, prefix + "0", codebook)
        generate_codes(node.right, prefix + "1", codebook)
    return codebook

def calculate_entropy(probabilities):
    return -sum(p * math.log2(p) for p in probabilities.values() if p > 0)

def calculate_average_length(probabilities, codebook):
    return sum(probabilities[s] * len(codebook[s]) for s in probabilities)

alphabet = ['A', 'B', 'C', 'D', 'E']

natural_weights = [0.40, 0.25, 0.15, 0.10, 0.10]
text_natural = ''.join(random.choices(alphabet, weights=natural_weights, k=1000))

text_random = ''.join(random.choices(alphabet, k=1000))

results = {}

for name, text in [("Природний текст", text_natural), ("Випадковий текст", text_random)]:
    probs = get_probabilities(text)
    tree = build_huffman_tree(probs)
    codebook = generate_codes(tree)
    
    H = calculate_entropy(probs)
    L = calculate_average_length(probs, codebook)
    
    results[name] = {'H': H, 'L': L, 'L_minus_H': L - H}
    
    print(f"--- {name} ---")
    for s in sorted(probs.keys()):
        print(f"Символ: {s} | Ймовірність: {probs[s]:.3f} | Код: {codebook[s]:<5} | Довжина: {len(codebook[s])}")
    print(f"H = {H:.5f}, L = {L:.5f}, L - H = {L - H:.5f}\n")

print("-" * 65)
print("--- ПОРІВНЯННЯ РЕЗУЛЬТАТІВ ---")
print()
print(f"{'Джерело':<22} | {'H (Ентропія)':<15} | {'L (Сер. довж.)':<15} | {'L - H'}")
print("-" * 65)

for name, data in results.items():
    print(f"{name:<22} | {data['H']:.5f}{'':<8} | {data['L']:.5f}{'':<8} | {data['L_minus_H']:.5f}")
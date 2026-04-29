import sys
import io
import numpy as np
import random
from collections import Counter
import math

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def generate_transition_matrix():
    matrix = np.array([
        [0.7, 0.2, 0.05, 0.05], # Після A дуже часто йде A
        [0.6, 0.2, 0.1,  0.1 ], # Після B теж часто йде A
        [0.5, 0.3, 0.1,  0.1 ], # Після C часто йде A або B
        [0.4, 0.4, 0.1,  0.1 ]  # Після D часто йде A або B
    ])
    return matrix

def generate_sequence(matrix, length=1000, alphabet=['A', 'B', 'C', 'D']):
    sequence = [random.choice(alphabet)]
    for _ in range(length - 1):
        prev_index = alphabet.index(sequence[-1])
        next_symbol = random.choices(alphabet, weights=matrix[prev_index])[0]
        sequence.append(next_symbol)
    return ''.join(sequence)

def generate_memoryless_sequence(length=1000, alphabet=['A', 'B', 'C', 'D']):
    return ''.join(random.choices(alphabet, k=length))

def calculate_entropy(text):
    frequencies = Counter(text)
    total = len(text)
    entropy = -sum((count / total) * math.log2(count / total) for count in frequencies.values())
    return entropy

def print_stats(text):
    freqs = Counter(text)
    total = len(text)
    return ", ".join(f"{k}:{freqs[k]/total:.3f}" for k in sorted(freqs.keys()))

matrix = generate_transition_matrix()


sample_markov = generate_sequence(matrix, length=1000)
sample_random = generate_memoryless_sequence(length=1000)

print("\n--- Фрагменти згенерованих послідовностей ---")
print(f"З пам'яттю : {sample_markov[:70]}...")
print(f"Без пам'яті: {sample_random[:70]}...\n")

lengths = [1000, 5000, 10000]

print("-" * 85)
print(f"{'Джерело':<25} | {'Довжина':<8} | {'Ентропія (H0)':<13} | {'Частоти символів'}")
print("-" * 85)

for l in lengths:
    # Генеруємо нові послідовності для кожного розміру
    seq_markov = generate_sequence(matrix, length=l)
    seq_random = generate_memoryless_sequence(length=l)

    ent_markov = calculate_entropy(seq_markov)
    ent_random = calculate_entropy(seq_random)

    print(f"{'З пам\'яттю 1-го порядку':<25} | {l:<8} | {ent_markov:.5f}       | {print_stats(seq_markov)}")
    print(f"{'Без пам\'яті (випадкове)':<25} | {l:<8} | {ent_random:.5f}       | {print_stats(seq_random)}")
    print("-" * 85)
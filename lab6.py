import sys
import io
import random
import matplotlib.pyplot as plt

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def generate_message(n=10000):
    """Генерує випадкове двійкове повідомлення."""
    return [random.choice([0, 1]) for _ in range(n)]

def transmit(message, p=0.1):
    """Моделює передачу через двійковий симетричний канал (BSC)."""
    received = []
    for bit in message:
        if random.random() < p:
            received.append(1 - bit)
        else:
            received.append(bit)
    return received

def encode_repetition(message):
    """Кодує повідомлення потрійним повторенням (кожен біт записується тричі)."""
    encoded = []
    for bit in message:
        encoded.extend([bit, bit, bit])
    return encoded

def decode_repetition(message):
    """Декодує повідомлення за правилом більшості."""
    decoded = []
    for i in range(0, len(message), 3):
        chunk = message[i:i+3]
        decoded.append(1 if sum(chunk) >= 2 else 0)
    return decoded

def count_errors(original, received):
    """Рахує кількість помилок між двома повідомленнями."""
    return sum(1 for a, b in zip(original, received) if a != b)

def run_experiment():
    message_length = 10000 
    original_message = generate_message(message_length)
    
    p_values = [0.01, 0.05, 0.1]
    errors_uncoded_list = []
    errors_coded_list = []

    print("-" * 55)
    print(f"| {'Ймовірність (p)':<15} | {'Без кодування':<15} | {'З кодуванням':<15} |")
    print("-" * 55)

    for p in p_values:
        received_uncoded = transmit(original_message, p)
        errors_uncoded = count_errors(original_message, received_uncoded)
        errors_uncoded_list.append(errors_uncoded)

        encoded_message = encode_repetition(original_message)
        received_encoded = transmit(encoded_message, p)
        decoded_message = decode_repetition(received_encoded)
        
        errors_coded = count_errors(original_message, decoded_message)
        errors_coded_list.append(errors_coded)

        print(f"| {p:<15} | {errors_uncoded:<15} | {errors_coded:<15} |")
    
    print("-" * 55)

    plt.figure(figsize=(8, 5))
    plt.plot(p_values, errors_uncoded_list, marker='o', linestyle='-', color='red', label='Без кодування')
    plt.plot(p_values, errors_coded_list, marker='s', linestyle='-', color='blue', label='Код повторення (x3)')
    
    plt.title('Залежність кількості помилок від рівня шуму в каналі')
    plt.xlabel('Ймовірність помилки каналу (p)')
    plt.ylabel(f'Кількість помилок (на {message_length} біт)')
    plt.legend()
    plt.grid(True)

    plt.savefig('plot.png')
    print("\nГрафік успішно збережено у файл 'plot.png'!")

if __name__ == "__main__":
    run_experiment()
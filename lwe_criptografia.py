import numpy as np
import random
# --- Parâmetros do Criptossistema LWE ---
n = 100
q = 997
sigma = 3.0

def generate_secret_key(dim_n, mod_q):
    return np.random.randint(0, mod_q, size=dim_n)

def text_to_bits(text):
    b = text.encode('utf-8')
    bits = []
    for byte in b:
        bits.extend([int(x) for x in format(byte, '08b')])
    return bits, len(b)

def bits_to_text(bits, num_bytes):
    bytes_list = []
    for i in range(0, len(bits), 8):
        byte_bits = bits[i:i+8]
        if len(byte_bits) < 8:
            byte_bits += [0] * (8 - len(byte_bits))
        byte_str = ''.join(str(b) for b in byte_bits)
        bytes_list.append(int(byte_str, 2))
    data = bytes(bytes_list[:num_bytes])
    return data.decode('utf-8', errors='replace')

def encrypt_bit(secret_key, message_bit):
    """
    Criptografa um único bit (0/1) e retorna (a, c2).
    """
    a = np.random.randint(0, q, size=n)
    e = int(round(np.random.normal(0, sigma)))
    dot_product = int(np.dot(a, secret_key))
    b = (dot_product + e) % q
    c2 = (b + message_bit * (q // 2)) % q
    return (a, int(c2))

def encrypt_text(secret_key, plaintext):
    """
    Criptografa todo o texto e retorna:
      - ciphertext: lista de (a, c2) para cada bit
      - num_bytes: número de bytes do texto em UTF-8
    """
    bits, num_bytes = text_to_bits(plaintext)
    ciphertext = [encrypt_bit(secret_key, bit) for bit in bits]
    return ciphertext, num_bytes

def decrypt_bit_with_key(secret_key, a, c2):
    """
    Decripta um único par (a, c2) com a chave correta, retornando 0 ou 1.
    """
    decrypted_value = (c2 - int(np.dot(a, secret_key))) % q
    lower_bound = q / 4
    upper_bound = 3 * q / 4
    return 1 if (lower_bound < decrypted_value < upper_bound) else 0

def decrypt_text(secret_key, ciphertext, num_bytes):
    """
    Decripta toda a lista de (a, c2) e reconstrói a string original.
    """
    bits = [decrypt_bit_with_key(secret_key, a, c2) for (a, c2) in ciphertext]
    return bits_to_text(bits, num_bytes)

def attacker_bruteforce_attempt_simple(ciphertext, dim_n, mod_q):
    attacker_bits = []
    for a, c2 in ciphertext:
        # chutando uma chave s_guess aleatória (uma tentativa por bit)
        s_guess = np.random.randint(0, mod_q, size=dim_n)
        decrypted_value_guess = (c2 - int(np.dot(a, s_guess))) % mod_q
        lower_bound = mod_q / 4
        upper_bound = 3 * mod_q / 4
        attacker_bits.append(1 if (lower_bound < decrypted_value_guess < upper_bound) else 0)
    return attacker_bits

# --- Demonstração principal ---
if __name__ == "__main__":
    print("="*60)
    print("DEMONSTRAÇÃO: LWE CRIPTOGRAFANDO UMA FRASE")
    print("="*60)
    print(f"Parâmetros: n = {n}, q = {q}, sigma = {sigma}\n")

    # Gera chave secreta
    s = generate_secret_key(n, q)
    print(f"Chave secreta s gerada: {s}\n")

    # Texto a ser criptografado
    plaintext = "Olá UNIFOR!! TCC Com Prof Wellington Brito - William Freire"
    print(f"Texto original: {plaintext}")

    # Criptografa
    ciphertext, num_bytes = encrypt_text(s, plaintext)
    #print(f"Ciphertext gerado: {ciphertext}.)\n")
    print(f"Ciphertext gerado: {len(ciphertext)} pares (um por bit). (bytes={num_bytes})\n")

    # Decriptografia legítima
    recovered = decrypt_text(s, ciphertext, num_bytes)
    print(f"Texto decriptografado (com chave correta): {recovered}")
    print("Sucesso na recuperação!" if recovered == plaintext else "Falha na recuperação.\n")




    # Ataque
    print("\nSimulação do atacante...")
    attacker_bits = attacker_bruteforce_attempt_simple(ciphertext, n, q)
    attacker_recovered = bits_to_text(attacker_bits, num_bytes)
    print(f"Resultado do atacante (texto estimado): {attacker_recovered}")


    # Compare acerto por bit
    original_bits, _ = text_to_bits(plaintext)
    correct_bits = sum(1 for i, b in enumerate(attacker_bits) if b == original_bits[i])
    total_bits = len(original_bits)
    accuracy = correct_bits / total_bits
    print(f"\nTaxa de acerto do atacante por bit: {correct_bits}/{total_bits} = {accuracy:.3f}")

    #print("\nObservação: como o atacante só chuta chaves aleatórias, a taxa de acerto tende a ~0.5")
    #print("e o texto recuperado pelo atacante será, em geral, lixo (gibberish).")
    print("="*60)

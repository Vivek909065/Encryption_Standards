# Constants from Lab Manual Tables
PI_TABLE = [57, 49, 41, 33, 25, 17, 9, 1, 58, 50, 42, 34, 26, 18, 10, 2, 59, 51, 43, 35, 27, 19, 11, 3, 60, 52, 44, 36, 63, 55, 47, 39, 31, 23, 15, 7, 62, 54, 46, 38, 30, 22, 14, 6, 61, 53, 45, 37, 29, 21, 13, 5, 28, 20, 12, 4]
SHIFT_TABLE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1] 
COMPRESSION_TABLE = [14, 17, 11, 24, 1, 5, 3, 28, 15, 6, 21, 10, 23, 19, 12, 4, 26, 8, 16, 7, 27, 20, 13, 2, 41, 52, 31, 37, 47, 55, 30, 40, 51, 45, 33, 48, 44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32] 

def hex_to_bin(hex_str):
    return bin(int(hex_str, 16))[2:].zfill(64)

def bin_to_hex(bin_str):
    return hex(int(bin_str, 2))[2:].upper().zfill(len(bin_str) // 4)

def permute(data, table):
    return "".join(data[i - 1] for i in table) 

def shift_left(data, n):
    return data[n:] + data[:n] 

def generate_round_keys(key_64bit):
    # Task 5: Parity drop 
    key_56bit = permute(key_64bit, PI_TABLE)
    left, right = key_56bit[:28], key_56bit[28:] 
    round_keys = []
    
    for shift in SHIFT_TABLE:
        # Task 5: Circular left shift 
        left, right = shift_left(left, shift), shift_left(right, shift)
        # Task 5: Merge and Compression [cite: 78, 79]
        merged = left + right
        round_keys.append(permute(merged, COMPRESSION_TABLE)) 
    return round_keys

# Task 6: Input Handling [cite: 81]
hex_key = "133457799BBCDFF1" # Example 16-hex digit key 
binary_key = hex_to_bin(hex_key)
keys = generate_round_keys(binary_key) 

# Task 6: Display round keys in Hexadecimal 
print(f"64-bit Key (Hex): {hex_key}")
print("-" * 30)
for i, r_key in enumerate(keys, 1):
    print(f"Round Key {i:02}: {bin_to_hex(r_key)}")

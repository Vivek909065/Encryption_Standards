# Initial and Final Permutation Tables from manual
IP_TABLE = [58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36, 28, 20, 12, 4, 
            62, 54, 46, 38, 30, 22, 14, 6, 64, 56, 48, 40, 32, 24, 16, 8, 
            57, 49, 41, 33, 25, 17, 9, 1, 59, 51, 43, 35, 27, 19, 11, 3, 
            61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39, 31, 23, 15, 7] 

FP_TABLE = [40, 8, 48, 16, 56, 24, 64, 32, 39, 7, 47, 15, 55, 23, 63, 31, 
            38, 6, 46, 14, 54, 22, 62, 30, 37, 5, 45, 13, 53, 21, 61, 29, 
            36, 4, 44, 12, 52, 20, 60, 28, 35, 3, 43, 11, 51, 19, 59, 27, 
            34, 2, 42, 10, 50, 18, 58, 26, 33, 1, 41, 9, 49, 17, 57, 25] 

def des_decrypt(ciphertext_hex, round_keys):
    # Convert hex ciphertext to 64-bit binary
    bin_data = hex_to_bin(ciphertext_hex) 
    
    # Step 1: Initial Permutation [cite: 90, 359]
    bin_data = permute(bin_data, IP_TABLE) 
    left, right = bin_data[:32], bin_data[32:]
    
    # Step 2: 16 Rounds with REVERSED Keys [cite: 361]
    # To decrypt, we use K16 first, then K15... down to K1
    for i in range(15, -1, -1):
        prev_left = left
        left = right
        # The f-function: Expansion -> XOR -> S-Box -> Straight P-Box
        f_output = des_function(right, round_keys[i])
        right = xor(prev_left, f_output) 
    
    # Step 3: Final Swap and Final Permutation [cite: 365]
    # Recombine in R16 L16 order
    combined = right + left
    decrypted_bin = permute(combined, FP_TABLE) 
    
    return bin_to_hex(decrypted_bin) 

# Helper to reverse key list for clarity
def get_decryption_keys(encryption_keys):
    return encryption_keys[::-1]

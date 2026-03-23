# Initial Permutation Table
IP = [58, 50, 42, 34, 26, 18, 10, 2,
      60, 52, 44, 36, 28, 20, 12, 4,
      62, 54, 46, 38, 30, 22, 14, 6,
      64, 56, 48, 40, 32, 24, 16, 8,
      57, 49, 41, 33, 25, 17, 9, 1,
      59, 51, 43, 35, 27, 19, 11, 3,
      61, 53, 45, 37, 29, 21, 13, 5,
      63, 55, 47, 39, 31, 23, 15, 7]

# Final Permutation Table
FP = [40, 8, 48, 16, 56, 24, 64, 32,
      39, 7, 47, 15, 55, 23, 63, 31,
      38, 6, 46, 14, 54, 22, 62, 30,
      37, 5, 45, 13, 53, 21, 61, 29,
      36, 4, 44, 12, 52, 20, 60, 28,
      35, 3, 43, 11, 51, 19, 59, 27,
      34, 2, 42, 10, 50, 18, 58, 26,
      33, 1, 41, 9, 49, 17, 57, 25]

# Expansion Table
E = [32, 1, 2, 3, 4, 5, 4, 5,
     6, 7, 8, 9, 8, 9, 10, 11,
     12, 13, 12, 13, 14, 15, 16, 17,
     16, 17, 18, 19, 20, 21, 20, 21,
     22, 23, 24, 25, 24, 25, 26, 27,
     28, 29, 28, 29, 30, 31, 32, 1]

# Straight Permutation Table
P = [16, 7, 20, 21,
     29, 12, 28, 17,
     1, 15, 23, 26,
     5, 18, 31, 10,
     2, 8, 24, 14,
     32, 27, 3, 9,
     19, 13, 30, 6,
     22, 11, 4, 25]

# Example S-Box (only one shown for simplicity)
SBOX = [[[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
         [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
         [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
         [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]]]

# Convert hex to binary
def hex_to_bin(s):
    return bin(int(s, 16))[2:].zfill(64)

# Convert binary to hex
def bin_to_hex(s):
    return hex(int(s, 2))[2:].upper()

# Permutation function
def permute(block, table):
    return ''.join(block[i-1] for i in table)

# XOR function
def xor(a, b):
    return ''.join('0' if i == j else '1' for i, j in zip(a, b))

# DES round function (simplified)
def des_round(left, right, key):
    expanded = permute(right, E)
    xored = xor(expanded, key[:48])  # simplified key usage
    
    # S-box substitution (simplified)
    row = int(xored[0] + xored[5], 2)
    col = int(xored[1:5], 2)
    sbox_val = SBOX[0][row][col]
    sbox_bin = bin(sbox_val)[2:].zfill(4)
    
    result = permute(sbox_bin * 8, P)
    new_right = xor(left, result)
    
    return right, new_right

# Main DES function
def des_encrypt(plaintext, key):
    pt_bin = hex_to_bin(plaintext)
    key_bin = hex_to_bin(key)
    
    # Initial Permutation
    pt_bin = permute(pt_bin, IP)
    
    left = pt_bin[:32]
    right = pt_bin[32:]
    
    # 16 rounds (simplified same key)
    for _ in range(16):
        left, right = des_round(left, right, key_bin)
    
    combined = right + left
    
    # Final Permutation
    cipher_bin = permute(combined, FP)
    
    return bin_to_hex(cipher_bin)

# Example usage
plaintext = "123456ABCD132536"
key = "AABB09182736CCDD"

cipher = des_encrypt(plaintext, key)
print("Cipher Text:", cipher)

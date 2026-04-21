print("welcome to the reverse party! you can write a binary number in the reverse bit format and we will reverse it for you! ta da da daaaaa! go and write!")
def reverse_bits(binary_string):
    """Reverses a binary string"""
    return binary_string[::-1]
bits = input("Enter a binary number in the reverse bit format: ")
reversed_bits = reverse_bits(bits)
print(f"Original bits: {bits}")
print(f"Reversed bits: {reversed_bits}")

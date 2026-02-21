import heapq
import random
import string
from collections import Counter

text_length = 1000
text = ''.join(random.choices(string.ascii_lowercase + " ", k=text_length))

print("Generated Text (first 100 chars):")
print(text[:100])
print()


frequency = Counter(text)


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

# Build Huffman Tree using Min Heap
heap = []

for char, freq in frequency.items():
    heapq.heappush(heap, Node(char, freq))

while len(heap) > 1:
    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    merged = Node(None, left.freq + right.freq)
    merged.left = left
    merged.right = right

    heapq.heappush(heap, merged)

root = heap[0]


#Generate Huffman Codes

codes = {}

def generate_codes(node, current_code=""):
    if node is None:
        return
    
    if node.char is not None:
        codes[node.char] = current_code
        return
    
    generate_codes(node.left, current_code + "0")
    generate_codes(node.right, current_code + "1")

generate_codes(root)


#Calculate Total Bits Required

total_bits = 0
for char in text:
    total_bits += len(codes[char])

print("Total Characters:", len(text))
print("Total Bits Required using Huffman:", total_bits)
print("Average Bits per Character:", total_bits / len(text))
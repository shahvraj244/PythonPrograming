# Get the list
cars = [
    ["Cadillac", "Black", "Big", 94500],
    ["Corvette", "Red", "little", 100000],
    ["Ford", "Blue", "Medium", 12340],
    ["BMW", "White", "Baby", 78900],
]
print(f"The size of the Cadillac ({cars[0][2]})")
print(f"The color of the Corvette ({cars[1][1]})")
print(f"The price of the Ford ({cars[2][3]})")
print(f"The name of the BMW ({cars[1][1]})")


#DNA sequences

dna = input("Enter a DNA sequence i.e. A, C, G, T:  ").upper()
dna_nucleotides = {'A', 'C', 'G', 'T'}

if len(dna) < 10 or any(ch not in dna_nucleotides for ch in dna):
    print("Incorrect DNA sequence")
    quit()
dna_str = {}
for i in range(len(dna) - 9):
    str = dna[i:i+10]
    dna_str[str] = dna_str.get(str, 0) + 1

loops = [l for l, count in dna_str.items() if count > 1]

if loops:
    for seq in sorted(loops):
        print(seq)
else:
    print("No repeated subsequences")



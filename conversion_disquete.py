"""Conversion Disket = 1.44mb a GB."""
D = 1.44
G = 1024

R = int(input("Digite la cantidad de disquetes: "))
C = D * R
RE = C / G
print(f'La cantidad de disquetes en GB es: {RE} GB')

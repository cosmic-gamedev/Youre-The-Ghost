import os

# Put all 51 maps here, separated by a separator like '---'
master_data = """
W,W,W,W,W
W,P,.,S,W
W,.,.,.,W
W,.,.,E,W
W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,.,W
W,W,W,.,.,W
W,S,.,.,E,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,G-R2,W
W,.,W,W,.,W
W,.,S,.,E,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,W,W
W,.,G-D2,.,S,W
W,.,W,.,.,W
W,.,E,.,.,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,S,.,W
W,.,W,W,.,W
W,.,G-R2,.,.,W
W,E,.,.,.,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,S,W
W,W,.,W,W,W
W,E,.,.,G-U2,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,.,W
W,G-R3,.,.,.,W
W,W,W,.,W,W
W,S,.,.,E,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,W,S,W
W,.,.,W,.,W
W,G-D2,.,.,.,W
W,E,.,W,.,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,S,W
W,.,W,W,.,W
W,.,.,G-L2,W
W,S,.,.,E,W
W,W,W,W,W,W




---




W,W,W,W,W,W
W,P,.,.,.,W
W,G-R2,.,S,W
W,.,W,W,W,W
W,.,.,.,E,W
W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,.,W
W,.,W,W,W,.,W
W,.,S,.,G-D2,.,W
W,.,W,W,W,.,W
W,.,.,.,E,.,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,S,W
W,.,W,G-R2,W,.,W
W,.,W,.,W,.,W
W,.,.,.,.,.,W
W,S,.,W,.,E,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,.,W
W,W,W,.,W,.,W
W,S,.,.,G-L2,.,W
W,.,W,W,W,.,W
W,.,.,S,.,E,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,G-D3,.,.,W
W,.,W,W,W,.,W
W,.,.,.,S,.,W
W,W,W,W,W,.,W
W,E,.,.,.,.,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,S,W
W,G-D3,W,.,W,.,W
W,.,W,.,W,.,W
W,.,W,.,W,.,W
W,.,.,.,.,E,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,.,W
W,.,W,W,S,W,W
W,.,.,G-R2-D2,.,.,W
W,W,W,S,W,.,W
W,E,.,.,.,.,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,.,W
W,W,G-D2,W,W,.,W
W,S,.,.,.,W,.,W
W,W,.,W,.,.,W
W,E,.,W,S,.,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,W,.,S,W
W,.,.,W,.,.,W
W,G-R3,.,G-R2,.,W
W,.,W,W,W,.,W
W,.,.,S,.,E,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,.,W
W,W,W,.,W,W,W
W,S,.,G-D2,.,S,W
W,W,W,.,W,W,W
W,E,.,.,.,.,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W
W,P,.,.,.,.,W
W,.,G-R4,.,.,.,W
W,W,W,W,W,.,W
W,S,.,.,G-U2,.,W
W,.,.,W,.,E,W
W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,W
W,.,W,W,G-D4,W,W,.,W
W,.,W,S,.,.,W,.,W
W,.,W,W,.,W,W,.,W
W,.,.,.,.,.,.,.,W
W,W,W,G-R3,W,W,W,.,W
W,E,.,.,.,S,.,.,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,S,W
W,.,W,W,W,W,W,.,W
W,.,W,.,.,.,W,.,W
W,.,.,G-R2,.,.,G-D3,W
W,.,W,.,.,.,W,.,W
W,.,W,W,S,W,W,.,W
W,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,W,.,S,W
W,W,W,.,.,W,.,W,W
W,S,.,.,.,.,.,.,W
W,.,G-R4,.,G-L4,.,W
W,.,.,.,.,.,.,.,W
W,W,W,.,.,W,.,W,W
W,E,.,.,.,W,.,S,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,W,.,.,S,W
W,.,W,.,W,.,W,W,W
W,.,W,.,.,.,.,.,W
W,.,W,G-D3,W,G-U3,W,.,W
W,.,.,.,.,.,.,W,
W,W,W,W,.,W,.,W,W
W,E,.,.,.,W,.,S,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,W
W,G-D4,W,W,W,W,W,.,W
W,.,.,.,S,.,W,.,W
W,W,W,W,.,W,W,.,W
W,S,.,W,.,.,.,.,W
W,.,.,W,G-R3,W,W,W
W,.,E,W,.,.,.,.,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,S,W
W,W,W,.,W,W,W,.,W
W,.,.,.,G-D3,.,W,.,W
W,.,W,W,.,W,W,.,W
W,.,W,.,.,.,.,.,W
W,.,W,.,W,W,W,W,W
W,S,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,W
W,G-R6,.,.,.,.,.,W
W,W,W,W,.,W,W,W,W
W,S,.,.,.,.,.,S,W
W,W,W,W,.,W,W,W,W
W,.,.,.,G-R4,.,.,.,W
W,E,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,W,S,.,.,W
W,.,W,.,W,W,W,.,W
W,.,W,.,.,.,G-D3,W
W,G-R3,W,.,W,.,.,W
W,.,.,.,W,.,W,.,W
W,.,W,W,W,.,W,.,W
W,S,.,.,.,.,W,E,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,S,W
W,W,W,W,.,W,W,W,W
W,.,.,G-R3,.,.,.,.,W
W,.,W,W,W,W,W,.,W
W,.,.,.,G-L3,.,.,.,W
W,W,W,W,.,W,W,W,W
W,E,.,.,.,.,.,S,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,W
W,.,W,W,G-S,W,W,.,W
W,S,W,.,.,.,W,S,W
W,.,W,.,W,.,W,.,W
W,.,.,.,W,.,.,.,W
W,W,W,.,W,.,W,W,W
W,E,.,.,W,.,.,.,W
W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,W
W,G-D6,W,W,W,.,W,W,W,.,W
W,.,.,.,W,.,W,.,.,.,W
W,W,W,.,W,.,W,.,W,W,W
W,S,.,.,.,G-R3,.,.,.,S,W
W,W,W,.,W,.,W,.,W,W,W
W,.,.,.,W,.,W,.,.,.,W
W,.,W,W,W,.,W,W,W,.,W
W,E,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,S,W
W,W,W,W,G-D5,W,.,W,W,W,W
W,.,.,.,.,.,W,.,.,.,W
W,.,W,W,W,.,W,.,W,.,W
W,.,W,S,W,.,.,.,W,.,W
W,.,W,.,W,W,W,W,W,.,W
W,.,.,.,.,.,G-L4,.,.,.,W
W,W,W,W,W,.,W,W,W,W,W
W,E,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,W,.,.,.,S,W
W,.,W,W,.,W,.,W,W,W,W
W,.,W,.,.,G-D4,.,.,.,.,W
W,.,W,.,W,W,W,W,W,.,W
W,.,.,.,W,S,.,.,W,.,W
W,W,W,.,W,W,W,.,W,.,W
W,S,.,.,.,G-R3,.,.,.,.,W
W,.,W,W,W,W,W,W,W,W,W
W,.,.,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,W
W,G-R8,.,.,.,.,.,.,.,.,W
W,W,W,W,W,.,W,W,W,W,W
W,S,.,.,W,.,W,.,.,S,W
W,W,W,.,W,.,W,.,W,W,W
W,.,.,.,.,G-U4,.,.,.,.,W
W,W,W,W,W,.,W,W,W,W,W
W,S,.,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W,W,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,W,.,.,.,.,W
W,W,W,W,.,W,.,W,W,W,W
W,S,.,.,.,G-D4,.,.,.,S,W
W,W,W,W,.,W,.,W,W,W,W
W,.,.,.,.,W,.,.,.,.,W
W,.,W,W,W,W,W,W,W,.,W
W,.,W,.,.,.,.,.,W,.,W
W,G-R6,.,.,S,.,.,.,.,W
W,E,.,W,W,W,W,W,.,.,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,W
W,.,W,W,W,G-D6,W,W,W,.,W
W,.,W,S,W,.,W,S,W,.,W
W,.,W,.,W,.,W,.,W,.,W
W,.,.,.,.,.,.,.,.,.,W
W,W,W,.,W,W,W,.,W,W,W
W,S,W,.,W,E,W,.,W,S,W
W,.,W,.,.,.,.,.,W,.,W
W,.,.,.,W,W,W,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,W
W,W,W,G-R5,W,W,W,W,W,.,W
W,S,W,.,.,.,.,.,W,.,W
W,.,W,W,W,W,W,.,W,.,W
W,.,.,.,S,.,W,.,.,.,W
W,W,W,W,W,.,W,W,W,G-D3
W,E,.,.,W,.,.,.,W,.,W
W,.,W,.,W,W,W,.,W,.,W
W,.,S,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,S,W
W,.,W,W,W,W,W,W,W,.,W
W,.,W,.,.,.,.,.,W,.,W
W,G-R6,.,.,S,.,.,.,.,W
W,W,W,W,W,.,W,W,W,W,W
W,.,.,.,W,.,W,.,.,.,W
W,.,W,.,G-D3,.,.,W,.,W
W,S,W,W,W,.,W,W,W,.,W
W,.,.,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,W,.,.,W,.,.,W
W,W,W,.,W,.,.,W,.,W,W
W,S,.,.,G-D4,.,.,G-U4,.,S,W
W,W,W,.,W,.,.,W,.,W,W
W,.,.,.,W,W,W,W,.,.,W
W,.,W,.,.,.,.,.,.,W,W
W,.,W,W,W,G-R4,W,W,W,.,W
W,S,.,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W,W,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,W
W,G-R8,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,.,W
W,S,.,.,.,.,.,.,W,.,W
W,W,W,W,W,W,W,.,W,.,W
W,E,.,.,.,.,W,.,W,.,W
W,W,W,W,W,.,W,.,W,.,W
W,S,.,.,.,.,G-U6,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W
W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,.,.,W
W,G-R10,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W
W,S,.,.,.,.,.,.,.,.,W,.,W
W,W,W,W,W,W,W,W,W,.,W,.,W
W,.,.,.,.,.,.,.,W,.,W,.,W
W,.,W,W,W,.,.,.,W,.,W,.,W
W,G-D4,W,S,.,.,W,.,.,.,.,.,W
W,.,W,W,W,.,W,W,W,W,W,.,W
W,.,.,.,W,.,.,.,.,.,W,.,W
W,W,W,.,W,W,W,W,W,.,W,E,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,W,.,.,.,W,.,S,W
W,W,W,W,.,W,.,W,.,W,.,W,W
W,S,.,.,.,G-D6,.,W,.,.,.,.,W
W,W,W,W,.,W,.,W,W,W,W,.,W
W,.,.,.,.,W,.,.,.,.,W,.,W
W,.,W,W,W,W,W,W,W,.,W,.,W
W,.,W,.,.,.,.,.,W,.,W,.,W
W,.,W,.,W,W,W,.,W,.,.,.,W
W,G-R8,.,W,S,W,.,W,G-L6,.,W
W,.,W,.,W,W,W,.,W,W,W,W,W
W,E,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,.,.,W
W,.,W,W,W,W,W,W,W,W,W,W,.,W
W,.,W,S,.,.,.,.,.,.,S,W,.,W
W,.,W,.,W,W,W,W,W,W,.,W,.,W
W,.,W,.,W,.,.,.,.,W,.,W,.,W
W,.,.,.,W,.,G-R3,.,W,.,.,.,W
W,.,W,.,W,.,.,.,.,W,.,W,.,W
W,.,W,.,W,W,W,W,W,W,.,W,.,W
W,.,W,S,.,.,.,.,.,.,S,W,.,W
W,.,W,W,W,W,W,W,W,W,W,W,.,W
W,.,.,.,.,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,W,S,.,W,.,.,.,W
W,W,W,W,.,W,W,.,W,.,W,W,W
W,.,.,.,.,.,W,.,W,.,W,.,W
W,.,W,W,W,.,W,.,.,.,W,.,W
W,G-R6,.,W,.,W,W,W,W,W,.,W
W,.,.,.,W,.,.,.,.,.,.,.,W
W,W,W,.,W,W,W,W,W,G-L6,W,W
W,S,W,.,.,.,.,.,W,.,.,.,W
W,.,W,W,W,W,W,.,W,.,W,W,W
W,.,.,.,S,.,W,.,W,.,W,S,W
W,E,.,.,.,.,W,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,.,.,W
W,G-R10,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W
W,S,.,.,.,.,.,.,.,.,W,.,W
W,W,W,W,W,W,W,W,W,.,W,.,W
W,E,.,.,.,.,.,.,W,.,W,.,W
W,W,W,W,W,W,W,.,W,.,W,.,W
W,S,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,.,W,.,W,W,W,W,W
W,.,.,.,W,.,W,.,.,.,.,S,W
W,.,G-U8,.,.,.,W,G-L6,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,.,S,W
W,.,W,W,W,W,W,W,W,W,W,W,W
W,.,W,.,.,.,.,.,.,.,.,.,W
W,.,W,.,W,W,W,W,W,W,W,.,W
W,.,.,.,W,S,.,.,.,S,W,.,W
W,W,W,G-R4,W,.,G-D3,.,W,.,W,.,W
W,S,W,.,W,.,.,.,W,.,W,.,W
W,.,W,.,W,W,W,W,W,.,W,.,W
W,.,W,.,.,.,.,.,.,.,W,.,W
W,.,W,W,W,W,W,W,W,W,W,.,W
W,.,.,.,.,.,.,.,.,.,.,E,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,W,.,.,.,.,.,W
W,W,W,W,W,.,W,.,W,.,W,W,W
W,S,.,.,W,.,W,.,W,.,.,S,W
W,W,W,.,W,.,.,.,W,.,W,W,W
W,.,.,.,.,G-R5,.,.,W,.,.,.,W
W,.,W,.,W,W,W,W,W,.,W,.,W
W,.,W,.,.,.,S,.,.,.,W,.,W
W,.,W,W,W,W,W,W,W,W,W,.,W
W,G-R8,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W
W,E,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,W,.,.,.,.,W,.,.,W
W,W,W,.,W,.,W,W,.,W,.,W,W
W,S,.,.,G-D4,.,W,S,.,G-D4,.,S,W
W,W,W,.,W,.,W,W,.,W,.,W,W
W,.,.,.,W,.,.,.,.,W,.,.,W
W,.,W,W,W,W,W,W,W,W,W,.,W
W,.,W,.,.,.,.,.,.,.,W,.,W
W,.,W,.,W,W,G-R4,W,W,.,W,.,W
W,.,.,.,W,S,.,S,W,.,.,.,W
W,W,W,W,W,W,.,W,W,W,W,W,W
W,E,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,.,S,W
W,G-R10,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W
W,S,.,.,.,.,.,.,.,.,W,.,W
W,W,W,W,W,.,W,W,W,.,W,.,W
W,.,.,.,.,.,.,.,W,.,W,.,W
W,.,W,W,W,.,.,.,W,.,W,.,W
W,.,.,S,.,.,W,.,W,.,W,.,W
W,.,W,W,W,.,W,.,W,.,W,.,W
W,.,.,.,W,.,.,.,W,.,.,.,W
W,W,W,.,W,W,W,W,W,W,W,E,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,.,.,.,.,.,.,W
W,G-R10,.,.,.,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W
W,S,.,.,W,.,.,.,.,.,W,.,W
W,W,W,.,W,.,W,W,W,.,W,.,W
W,.,.,.,W,.,W,S,W,.,W,.,W
W,.,W,W,W,.,W,.,W,.,W,.,W
W,.,.,.,.,.,W,G-D3,W,.,W,.,W
W,.,W,.,W,W,W,.,W,.,W,.,W
W,.,.,.,W,S,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,E,W
W,W,W,W,W,W,W,W,W,W,W,W,W




---




W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W
W,P,.,.,.,.,W,.,.,.,.,.,W,.,.,.,.,.,W,.,.,.,.,.,W,.,.,.,S,W
W,.,W,W,W,.,W,.,W,W,W,.,W,.,W,W,W,.,W,.,W,W,W,.,W,.,W,W,W,W
W,.,W,S,W,.,.,.,W,S,W,.,.,.,W,S,W,.,.,.,W,S,W,.,.,.,.,.,.,W
W,.,W,.,W,W,W,W,W,.,W,W,W,W,W,.,W,W,W,W,W,.,W,W,W,W,W,W,.,W
W,.,.,.,.,.,G-R10,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,S,W,.,W
W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,W,W,W,.,W
W,.,.,.,.,.,.,.,W,.,W,.,.,.,.,.,.,.,W,.,W,.,.,.,.,.,.,W,.,W
W,.,W,W,W,W,W,.,W,.,W,.,W,W,W,W,W,.,W,.,W,.,W,W,W,W,.,W,.,W
W,.,W,S,.,.,W,.,.,.,.,.,W,S,.,.,W,.,.,.,.,.,W,S,.,W,.,.,.,W
W,.,W,W,W,.,W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,W,W,W,.,W,W,W,.,W
W,.,.,.,W,.,.,.,G-D5,.,.,.,.,.,W,.,.,.,G-D5,.,.,.,.,.,W,.,.,.,W
W,W,W,.,W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,W,W,W,W,.,W,W,W,.,W,W
W,S,W,.,.,.,.,.,.,.,.,.,W,.,.,.,.,.,.,.,.,.,W,.,.,.,W,S,.,W
W,.,W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,W,W,W,W,.,W,W,W,.,W,W,W,W
W,.,.,.,.,.,.,G-L10,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,W,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,W,W,W,W,W,W,.,W,W,W,.,W,W
W,S,.,.,.,.,.,.,.,.,W,.,W,S,.,.,.,.,.,.,.,.,W,.,W,S,W,.,.,W
W,W,W,W,W,W,W,W,W,.,W,.,W,W,W,W,W,W,W,W,W,.,W,.,W,.,W,.,W,W
W,.,.,.,G-R12,.,.,.,.,.,.,.,.,.,.,.,.,.,.,.,W,.,W,.,W,.,W,.,W
W,.,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,.,W,.,W,.,W,.,W,.,W,
W,.,W,S,.,.,.,.,.,.,.,.,.,.,.,S,.,.,W,.,.,.,W,.,W,.,.,.,W
W,.,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,.,W,W,W,W,W,.,W,W,W,W,W
W,.,.,.,G-D4,.,.,.,.,.,.,.,W,.,.,.,W,.,.,.,G-U4,.,.,.,.,.,.,.,W
W,W,W,W,W,W,W,W,W,W,W,.,W,.,W,.,W,W,W,W,W,W,W,W,W,W,W,.,W
W,S,.,.,.,.,.,.,.,.,W,.,W,.,W,.,W,S,.,.,.,.,.,.,.,.,W,.,W
W,W,W,W,W,W,W,W,W,.,W,.,W,.,W,.,W,W,W,W,W,W,W,W,W,W,.,W,.,W
W,.,.,.,.,.,.,.,W,.,.,.,G-R5,.,.,.,.,.,.,.,.,.,W,.,.,.,W,.,W
W,.,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,.,W,.,W,W,W,E,W
W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W,W
"""
def create_level_files(data):
    if not os.path.exists("LevelData"):
        os.makedirs("LevelData")

    levels = data.strip().split('---')
    for i, content in enumerate(levels, 1):
        filename = f"LevelData/Level_{i}.txt"
        with open(filename, "w") as f:
            f.write(content.strip())
        print(f"Created: {filename}")

create_level_files(master_data)

#7 SEGMENTOS

# Test de display 7 segmentos - Raspberry Pi Pico W
# Segmentos:  a=GP0  b=GP1  c=GP2  d=GP3
#             e=GP4  f=GP5  g=GP6
# Cátodo común: COM → GND

from machine import Pin
from time import sleep

# Pines para cada segmento (a, b, c, d, e, f, g)
segmentos = [Pin(i, Pin.OUT) for i in range(7)]

# Qué segmentos encender para cada dígito (0-9)
# Orden: a  b  c  d  e  f  g
digitos = [
    [1, 1, 1, 1, 1, 1, 0],  # 0
    [0, 1, 1, 0, 0, 0, 0],  # 1
    [1, 1, 0, 1, 1, 0, 1],  # 2
    [1, 1, 1, 1, 0, 0, 1],  # 3
    [0, 1, 1, 0, 0, 1, 1],  # 4
    [1, 0, 1, 1, 0, 1, 1],  # 5
    [1, 0, 1, 1, 1, 1, 1],  # 6
    [1, 1, 1, 0, 0, 0, 0],  # 7
    [1, 1, 1, 1, 1, 1, 1],  # 8
    [1, 1, 1, 1, 0, 1, 1],  # 9
]

def mostrar(numero):
    for i, seg in enumerate(segmentos):
        seg.value(digitos[numero][i])

print("Probando 7 segmentos: 0 al 9")

while True:
    for numero in range(10):
        print(f"Mostrando: {numero}")
        mostrar(numero)
        sleep(1)
        
        
#SERVOMOTOR

from machine import PWM, Pin
from time import sleep

servo = PWM(Pin(16), freq=50)

while True:
    servo.duty_u16(1640)   # 0 grados
    sleep(1)
    servo.duty_u16(4915)   # 90 grados
    sleep(1)
    servo.duty_u16(8190)   # 180 grados
    sleep(1)


#POTENCIOMETRO

from machine import ADC, Pin
import time

pot = ADC(Pin(26))
productos = ["Laptop", "Tablet", "Celular"]

while True:
    valor = pot.read_u16()
    # Dividimos el rango ADC en 3 partes
    if valor < 21845:      # ~1/3 de 65535
        producto = productos[0]
    elif valor < 43690:    # ~2/3 de 65535
        producto = productos[1]
    else:
        producto = productos[2]
    
    print(f"Producto elegido: {producto}")
    time.sleep(1)
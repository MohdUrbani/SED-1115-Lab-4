# SED1115 Lab 4
from machine import UART, Pin
import time

# Initialize UART1 (pins from expansion board)
uart = UART(1, baudrate=9600, tx=Pin(8), rx=Pin(9))
uart.init(bits=8, parity=None, stop=1)

print("=== UART Chat Simulation Started ===")
print("Connect GP8 (TX) to GP9 (RX) to test loopback.")
print("Messages you type will be echoed back.\n")

last_keep_alive = time.ticks_ms()

while True:
    # Send a periodic keep-alive message every 5 seconds
    if time.ticks_diff(time.ticks_ms(), last_keep_alive) > 5000:
        keep_alive = "Keep-alive: " + str(time.time()) + "\n"
        uart.write(keep_alive)
        print("Sent:", keep_alive.strip())
        last_keep_alive = time.ticks_ms()

    # Check for any received UART data
    if uart.any():
        data = uart.read()
        if data:
            try:
                decoded = data.decode('utf-8').strip()
            except:
                decoded = str(data)
            print("Received:", decoded)

    # Optional: allow user input for messages
    try:
        msg = input("Enter message (or press Enter to skip): ")
        if msg:
            uart.write(msg + "\n")
    except EOFError:
        pass

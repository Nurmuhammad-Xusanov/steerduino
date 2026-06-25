import pygame
import serial 
import time

SERIAL_PORT = '/dev/ttyUSB0'  
BAUD_RATE = 115200

STEERING_AXIS = 0
GAS_AXIS = 2  

try: 
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    print(f"Connected to Arduino on {SERIAL_PORT}")
    time.sleep(2) 
except Exception as e:
    print(f"Error connecting to Arduino: {e}")
    ser = None
    
pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No wheel connected.")
    exit()
    
wheel = pygame.joystick.Joystick(0)
wheel.init()
print(f"Wheel initialized: {wheel.get_name()}")

try:
    while True:
        pygame.event.pump()
        
        steering_raw = wheel.get_axis(STEERING_AXIS)
        steering_angle = int((steering_raw + 1.0) * 90)  
        
        gas_raw = wheel.get_axis(GAS_AXIS)
        gas_speed = int((gas_raw + 1.0) * 128) if gas_raw >= -1.0 else 0
        
        data_packet = f"S{steering_angle};V{gas_speed}\n"
        
        if ser and ser.is_open:
            ser.write(data_packet.encode('utf-8'))
            
            if ser.in_waiting > 0:
                reply = ser.readline().decode('utf-8').strip()
                print(f"Sent: {data_packet.strip()} | Arduino: {reply}      ", end='\r')
                
        time.sleep(0.02)
        
except KeyboardInterrupt:
    print("\nExiting...")
finally:
    if ser and ser.is_open:
        ser.close()
    pygame.quit()
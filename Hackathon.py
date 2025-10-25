from djitellopy import Tello
import cv2
import math
import time
import numpy as np

class OrbitDrone:
    def __init__(self):
        self.drone = Tello ()
        self.drone.connect()
        print(f"Battery: {self.drone.get_battery()}%")

        def orbit_house(self, radius=5, altitude=3, speed=0.5, rotations=1):
            """
            Fly a circular orbit around starting position
            
            Args: 
                radius: orbit radius in meters
                altitude: height above ground in meters
                speed: velocity in m/s
                rotations: number of complete circles
           """
            print("Starting orbit mission...")

            self.drone.takeoff()
            time.sleep(2)

            self.drone.move_up(int(altitude * 100))
            time.sleep(2)

            circumference = 2 * math.pi * radius
            total_time = (circumference * rotations) / speed

            segments = 36 #10 degs per segment
            angle_per_segment = 360 / segments
            time_per_segment = total_time / (segments * rotations)

            print(f"Orbiting for {rotations} rotation(s)")
            print(f"Total time: {total_time:.1f} seconds")

            for rotation in range(rotations):
                for segment in range(segments):
                    current_angle = (segment * angle_per_segment) * (math.pi / 180)
                    next_angle = ((segment + 1) * angle_per_segment) * (math.pi / 180)

                    chord_lenght = 2 * radius * mas.sin(angle_per_segment * math.pi / 360)

                    self.drone.move_forward(int(chord_lenght * 100))
                    self.drone.rotate_clockwise(int(angle_per_segment))

                    time.sleep(time_per_segment)

                    print(f"rotation {rotation + 1}: Segment {segment+1}/{segments} ")

            print("Orbit complete, returning home")
            self.drone.move_back(int(radius * 100))
            time.sleep(2)
            self.drone.land()

drone = OrbitDrone()
drone.orbit_house(radius=5, altitude=3, speed=0.5, rotations=2)
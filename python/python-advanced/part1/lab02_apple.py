#  File name: lab02_apple.py
#  Description: Solution for the 'Class and Instance Variables LAB' from Python Advanced: OOP
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-14
#  Version: 1.0
#  License: Apache
#

import random


class Apple:
    counter = 0
    weight_package = 0

    def __init__(self, weight):
        self.weight = weight
        Apple.counter += 1
        Apple.weight_package += weight
        

if __name__ == "__main__":
    while True:
        weight = random.uniform(0.2, 0.5)
        if weight + Apple.weight_package > 300 or Apple.counter == 1000:
            break
        Apple(weight)
    print(f"Apples processed: {Apple.counter}")
    print(f"Total package weight: {Apple.weight_package:.2f}")



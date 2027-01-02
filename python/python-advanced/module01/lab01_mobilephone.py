#  File name: lab01_mobilephone.py
#  Description: A possible solution for the 'Classes, Instances, Attributes, Methods LAB' from Python Python Advanced: Object-Oriented Programming
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-13
#  Version: 1.0
#  License: Apache
#

class MobilePhone:
    def __init__(self, number):
        self.number = number

    def turn_on(self):
        return f'mobile phone {self.number} is turned on'

    def turn_off(self):
        return 'mobile phone is turned off'
    
    def call(self, number):
        return f'calling {number}'
        




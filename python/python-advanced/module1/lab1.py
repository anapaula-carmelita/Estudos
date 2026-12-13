class MobilePhone:
    def __init__(self, number):
        self.number = number

    def turn_on(self):
        return f'mobile phone {self.number} is turned on'

    def turn_off(self):
        return 'mobile phone is turned off'
    
    def call(self, number):
        return f'calling {number}'
        




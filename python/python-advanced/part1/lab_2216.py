class Scanner:
    def scan(self):
        print("Scan")

class Printer:
    def print(self):
        print("print from Printer")

class Fax:
    def send(self):
        print("Send")
    
    def print(self):
        print("print from Fax")
        
class MFD_SPF(Scanner, Printer, Fax):
    pass

class MFD_SFP(Scanner, Fax, Printer):
    pass



if __name__ == "__main__":
    mfd_spf = MFD_SPF()
    print("--- MFD_SPF (Scanner, Printer, Fax) ---")
    mfd_spf.scan()
    mfd_spf.print()
    mfd_spf.send()

    print()

    mfd_sfp = MFD_SFP()
    print("--- MFD_SFP (Scanner, Fax, Printer) ---")
    mfd_sfp.scan()
    mfd_sfp.print()
    mfd_sfp.send()

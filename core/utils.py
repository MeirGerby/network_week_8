


def user_input():
    while True:
        ip: str = input() 
        mask: str = input()
        print("=" * 20)
        print("user input".center(20))
        print("check if there is four octats")
        print("each one staies between 0-255")
        print("check if the mask build correctly")
        print("break if it is good")
        break



def get_network_address():
    print("") 


def get_broadcast_address():
    pass 


def calculate_number_of_hosts():
    pass 

def represent_mask(): 
    """represent the mask in CIDR format"""
    pass 


def check_mask_type():
    """checks if the mask is classful or classless"""
    pass 




def ip_correction(ip):
    """check if ip has four octets"""
    octets = [int(x) for x in ip.split('.')]
    if len(octets) == 4:
        return True
    else:
        return False






def user_input() -> list[str]:
    while True:
        ip: str = input("Enter your ip") 
        mask: str = input("Enter the mask")
        bin_list = convert_mask(mask)
        print("=" * 20)
        print("user input".center(20))
        if not check_octets(ip):
            print("Error: ip must have four octets")
        elif not check_octets(mask):
            print("Error: mask must have four octets")
        elif check_values(ip):
            print("Error: ip must be between 0-255")
        
        elif check_values(mask):
            print("Error: mask must be between 0-255")
        for i in bin_list:
            if not mask_validate(i):
                print("""Error: the mask must starts with ones' and end with zeros""")
                break
        else:
            break
    return [ip, mask]



def get_network_address(ip_and_mask: list[str]):
    mask = ip_and_mask[1]
    ip = ip_and_mask[0]
    ip = "".join(convert_mask(ip))
    mask = "".join(convert_mask(mask))
    mask = mask_by_split(mask) 
    zero = 32 - len(mask[0])
    ip = ip[:zero]
    ip += '0' * len(mask[0])
    return ip 
        


def get_broadcast_address(ip_and_mask):
    mask = ip_and_mask[1]
    ip = ip_and_mask[0]
    ip = "".join(convert_mask(ip))
    mask = "".join(convert_mask(mask))
    mask = mask_by_split(mask) 
    zero = 32 - len(mask[0])
    ip = ip[:zero]
    ip += '1' * (len(mask[0]))
    return ip 


def calculate_number_of_hosts(ip_and_mask):
    mask = ip_and_mask[1]
    mask = "".join(convert_mask(mask))
    mask = mask_by_split(mask) 
    num_zero = 32 - len(mask[0])
    num_zero **= 2
    return num_zero - 2

def represent_mask(ip_and_mask): 
    """represent the mask in CIDR format"""
    mask = ip_and_mask[1]
    mask = "".join(convert_mask(mask))
    mask = mask_by_split(mask) 
    num_ones = 32 - len(mask[1])
    return f"{ip_and_mask[0]} /{num_ones}"
     


def check_mask_type(mask):
    """checks if the mask is classful or classless"""
    pass 




def check_octets(ip):
    """check if ip or mask has four octets"""
    octets = [int(x) for x in ip.split('.')]
    if len(octets) == 4:
        return True
    else:
        return False

def check_values(ip_or_mask):
    """check if ip or mask is between 0 and 255"""
    ip_or_mask = ip_or_mask.split('.')
    for  num  in  ip_or_mask:
        if int(num) <0 or int(num) > 255:
            return False 
    return True 

def convert_mask(mask):
    """convert mask to bin"""
    mask = mask.split('.')
    bin_list = []
    for num in mask:
        bin_list.append(str(bin(int(num))[2:]))
    return bin_list

def mask_validate(bin_sequence: str) -> bool:
    """check the sequence starts with just ones' and ends with just zeros"""
    if (bin_sequence.startswith('1') 
        and bin_sequence.endswith('0')
        and '01' not in bin_sequence):
        return True
        
    return False  

def mask_by_split(mask): 
    inx = mask.index('0')
    o_list = mask[:inx]
    z_list = mask[inx:]
    return [o_list, z_list] 

def binary_to_decimal(b): 
    d, p = 0, 0
    while b:
        d += (b % 10) * (2 ** p)
        b //= 10
        p += 1

    return d 

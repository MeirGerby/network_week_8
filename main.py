from core import utils 



def main():
    ip_and_mask = utils.user_input()
    net_work_add = utils.get_network_address(ip_and_mask)
    broadcast = utils.get_broadcast_address(ip_and_mask)
    hosts = utils.calculate_number_of_hosts(ip_and_mask)
    rep = utils.represent_mask(ip_and_mask) 
    




if __name__ == "__main__":
    main()
import random

def generate_amex():
    bin_prefix = random.choice(['34', '37']) + ''.join(str(random.randint(0,9)) for _ in range(4))
    remaining_digits = 15 - len(bin_prefix)
    account_number = ''.join(str(random.randint(0,9)) for _ in range(remaining_digits))
    return bin_prefix + account_number

def generate_extras(card_number):
    bin_part = card_number[:6].replace(' ', '')
    extras = []
    
    for _ in range(4):
        random_digits = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        masked_number = bin_part + random_digits + 'xxxx'
        exp_month = str(random.randint(1, 12)).zfill(2)
        exp_year = random.randint(2026, 2032)
        extras.append(f"{masked_number}|{exp_month}|{exp_year}|rnd")
    
    return extras

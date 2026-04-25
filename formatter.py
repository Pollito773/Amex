import random
from card_generator import generate_extras

def format_amex_message(card_number, bin_info):
    if not card_number or len(card_number.strip()) != 15:
        return None
    
    cc = card_number.strip()
    exp_month = str(random.randint(1, 12)).zfill(2)
    exp_year = str(random.randint(2026, 2032))   # FIX: año completo con "20"
    cvv = ''.join([str(random.randint(0, 9)) for _ in range(4)])

    main_card = f"{cc}|{exp_month}|{exp_year}|{cvv}"
    extra_cards = generate_extras(cc)  # Todos los extras

    # Datos del BIN - ahora bin_lookup.py los provee correctamente
    country_flag = bin_info.get('flag', '🏳')
    country_name = bin_info.get('country', 'UNKNOWN')
    brand        = bin_info.get('brand', bin_info.get('scheme', 'UNKNOWN'))
    bank         = bin_info.get('bank', 'UNKNOWN')
    batch_id     = bin_info.get('batch_id', 'B000000')

    if not extra_cards:
        extra_cards = [f"{cc[:12]}xxxx|{exp_month}|{exp_year}|rnd"]

    extras_lines = "\n".join(f"<b>⤿</b> <code>{e}</code>" for e in extra_cards)

    message = (
        f"<b>[{country_flag}]</b> 𝙔𝙐𝙎𝙀𝙋𝙀 𝙎𝘾𝙍𝘼𝙋𝙋𝙀𝙍 𝘼𝙈𝙀𝙓 <b>- [#{batch_id}]</b>\n"
        f"<b>━━━━━━━━╰☆╮━━━━━━━━</b>\n"
        f"<b>Card ⤿</b> <code>{main_card}</code>\n"
        f"<b>Status ⤿ Approved ✅</b>\n"
        f"<b>Keyword ⤿ Succeeded!</b>\n"
        f"<b>━━━━━━━━╰☆╮━━━━━━━━</b>\n"
        f"<b>Country ⤿</b> <code>{country_name}</code> <b>[{country_flag}]</b>\n"
        f"<b>Brand ⤿</b> <code>{brand}</code>\n"
        f"<b>Bank ⤿</b> <code>{bank}</code>\n"
        f"<b>━━━━━━━━╰☆╮━━━━━━━━</b>\n"
        f"<b>糸 Extrapolated Extra:</b>\n"
        f"{extras_lines}\n"
        f"<b>━━━━━━━━╰☆╮━━━━━━━━</b>"
    )

    return message

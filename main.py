import time
from bot_handler import bot, send_to_channel, create_keyboard
from card_generator import generate_amex
from bin_lookup import fetch_bin_info
from formatter import format_amex_message

def main():
    print("🚀 Bot encendido")
    seen_cards = set()
    
    try:
        while True:
            try:
                card_number = generate_amex()
                if card_number in seen_cards:
                    continue
                seen_cards.add(card_number)
                
                bin_info = fetch_bin_info(card_number)
                
                if not bin_info:
                    print(f"❌ BIN no encontrado: {card_number[:6]}")
                    continue
                    
                scheme = bin_info.get('scheme', '').lower()
                if not any(kw in scheme for kw in ["american", "amex"]):
                    print(f"⏩ Saltando esquema: {scheme}")
                    continue
                
                print(f"✅ ¡Amex encontrada! Enviando...")
                    
                message = format_amex_message(card_number, bin_info)
                if not message:
                    continue
                
                keyboard = create_keyboard()
                send_to_channel(message, keyboard)
                
                # Espera 30 segundos antes de buscar la siguiente
                time.sleep(30)
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"⚠️ Error en bucle: {e}")
                time.sleep(10)
                
    except KeyboardInterrupt:
        print("🛑 Bot apagado")

if __name__ == "__main__":
    main()
    

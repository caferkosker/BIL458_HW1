def binary_to_decimal(binary_str):
    """
    Kullanıcıdan alınan binary (ikilik) tabandaki string veriyi 
    onluk (decimal) tabana çevirir.
    """
    try:
        
        decimal_value = int(binary_str, 2)
        return decimal_value
    except ValueError:
        return "Hata: Girdiğiniz sayı geçersiz. Lütfen sadece 0 ve 1 kullanın."

if __name__ == "__main__":
    print("--- Binary to Decimal Converter ---")
    user_input = input("İkilik (binary) tabanda bir sayı giriniz: ")
    
    result = binary_to_decimal(user_input)
    
    if isinstance(result, int):
        print(f"Girdiğiniz sayının onluk (decimal) karşılığı: {result}")
    else:
        print(result)
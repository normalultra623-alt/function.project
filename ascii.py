# metn = input("Mətn daxil edin: ")

# netice = ""

# for herf in metn:
#     if herf.isalpha():  
#         sira = ord(herf.lower()) - 96
#         netice += str(sira) + ","
#     else:
#         netice += " "  

# print(netice.rstrip(","))




# ferma = ('at', 'inek', 'inek', 'keci', 'qoyun', 'qoyun', 'qoyun', 'inek', 'at', 'toyuq', 'inek', 'inek', 'keci', 'at', 'keci', 'qoyun', 'inek', 'at', 'toyuq', 'inek', 'keci', 'keci', 'inek', 'toyuq', 'inek', 'toyuq', 'keci', 'toyuq', 'at', 'keci', 'at', 'keci', 'inek', 'qoyun', 'keci', 'at', 'qoyun', 'inek', 'inek', 'toyuq', 'at', 'at', 'toyuq', 'at', 'inek', 'toyuq', 'inek', 'toyuq', 'toyuq', 'qoyun')

# qiymetler = {'at': 1200, 'inek': 900, 'toyuq': 50, 'keci': 300, 'qoyun': 150}

# yarisi = len(ferma) 

# boyuk_hisse = ferma[:yarisi]
# kicik_hisse = ferma[yarisi:]

# boyuk_sum = 0
# for heyvan in boyuk_hisse:
#     boyuk_sum += qiymetler[heyvan]

# kicik_sum = 0
# for heyvan in kicik_hisse:
#     kicik_sum += qiymetler[heyvan]

# print("Böyük hissə:", boyuk_sum)
# print("Kiçik hissə:", kicik_sum)

# ferq = abs(boyuk_sum - kicik_sum)
# odenis = ferq / 2

# print("Ödənəcək məbləğ:", odenis)

# ----------------------------------------------


# def string_to_binary(text):
#     result = ""

#     for ch in text:
#         binary = bin(ord(ch))[2:]  
#         result += binary + " "

#     return result.strip()


# input_text = 'Men Python 3 oyrenirem'
# output = string_to_binary(input_text)
# print(output)


# def rgb_to_hex(color_input):
#     numbers = color_input[11:-1]  
    
#     rgb_values = numbers.split(", ")
    
#     hex_result = "#"
    
#     for num in rgb_values:
#         hex_value = hex(int(num))[2:] 
        
#         if len(hex_value) == 1:
#             hex_value = "0" + hex_value
        
#         hex_result += hex_value
    
#     return "color: " + hex_result


# input_text = "color: rgb(244, 123, 12)"
# print(rgb_to_hex(input_text))
# -----------------------------


# def to_decimal(user_input):
#     base, number = user_input.split()
#     base = int(base)

#     result = 0
#     power = 0

#     for digit in reversed(number):
#         result += int(digit) * (base ** power)
#         power += 1

#     return result


# input_text = "3 120012012"
# print(to_decimal(input_text))
# def ilk_herf(soz):
#     sozler=soz.split()
#     netice=''

#     for soz in sozler:
#         netice+=soz[0].upper()

#         return netice
# BMT='birlesmis milletler teskilati'
# print(ilk_herf(BMT))

# metn = input("Metni daxil et: ")

# for herf in metn:
#     ascii_kod = ord(herf)          
#     binary = bin(ascii_kod)[2:]   
#     print(binary, end=" ")




# metn = input("Rengi daxil et: ")

# rgb_hisse = metn[11:-1]

# ededler = rgb_hisse.split(",")

# r = int(ededler[0].strip())
# g = int(ededler[1].strip())
# b = int(ededler[2].strip())

# hex_r = hex(r)[2:].zfill(2)
# hex_g = hex(g)[2:].zfill(2)
# hex_b = hex(b)[2:].zfill(2)

# print(f"color: #{hex_r}{hex_g}{hex_b}")

# --------------------------------------

# def chstr(metn, deyis1, ogren=None):
#     if metn.startswith("kitabi"):
#         metn = metn.replace("kitabi", "kitab")

#     metn = metn.replace("sehve", deyis1)

#     if ogren:
#         metn = metn.replace("orgen", ogren)

#     return metn


# netice = chstr(
#     "kitabi sehve-sehve oxumalisan ki,orgenesen",
#     "sehife",
#     ogren="oyren"
# )

# print(netice)


# ----------------------------

# def faiz_ferqi(ilk, yeni):
#     if ilk == 0:
#         print("0-a bölmək olmaz!")
#         return

#     ferq = ((yeni - ilk) / ilk) * 200
#     print(f"Faiz fərqi: {ferq:.2f}%")
    


# faiz_ferqi(200, 60)
# faiz_ferqi(200, 150)


# def big_dif_sml(*ededler):
#     en_boyuk=max(ededler)
#     en_kicik=min(ededler)
#     return en_boyuk-en_kicik

# print(big_dif_sml(6,3,8,9,2))


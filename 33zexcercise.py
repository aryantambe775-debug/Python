def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"

phone_num = get_phone(country =91, area=797, first=791, last=1440)

print(phone_num)


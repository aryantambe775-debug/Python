def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
#    for value in kwargs.values():
#        print(value, end=" ")

    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} {kwargs.get('state')} {kwargs.get('pin')}")

shipping_label("Dr.", "Spongebob", "Squarepants", "II",
               street="Kalina-Kurla Rd"
              ,apt="101"
              ,city="Mumbai"
              ,state="Maharashtra"
              ,pin="400029")


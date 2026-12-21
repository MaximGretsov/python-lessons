def format_ip(a: int, b: int, c: int, d: int) -> str:
    """Возвращает IPv4-адрес в пяти форматах, по одному на строку."""
    decimal = "{}.{}.{}.{}".format(a, b, c, d)
    binary = "{:b}.{:b}.{:b}.{:b}".format(a, b, c, d)
    octal = "{:o}.{:o}.{:o}.{:o}".format(a, b, c, d)
    hexadecimal = "{:x}.{:x}.{:x}.{:x}".format(a, b, c, d)
    binary_8bit = "{:08b}.{:08b}.{:08b}.{:08b}".format(a, b, c, d)

    return "\n".join((decimal, binary, octal, hexadecimal, binary_8bit))


a, b, c, d = map(int, input().split())
print(format_ip(a, b, c, d))
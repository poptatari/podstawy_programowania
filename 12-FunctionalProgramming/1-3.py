def ms_to_kmh(ms):
    return ms * 3.6

m_per_second = float(input('Enter speed in m/s: '))

print(f'{m_per_second}m/s = {ms_to_kmh(m_per_second)}km/h')
m_per_second = float(input('Enter speed in m/s: '))
ms_to_kmh = lambda ms: ms * 3.6

print(f'{m_per_second}m/s = {ms_to_kmh(m_per_second)}km/h')
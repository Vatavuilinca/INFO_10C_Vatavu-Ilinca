from enum import Enum
class cuvinte(Enum):
    soare = 1
    luna = 2
print(cuvinte.soare == cuvinte.luna)
print(cuvinte.soare == 1)

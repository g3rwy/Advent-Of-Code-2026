import itertools

# barcodes = """
# ??bg?v??
# ???
# ?rv
# rgbrgbrgbr
# o??v???y
# ??b?????
# """.strip().splitlines()[0]



# Part 1
# barcodes = open('input.txt').read().strip().splitlines()

def is_valid_instruction(barcode, instruction):
    instruction_str = ''.join(instruction)
    result = True
    for start in range(0, len(barcode), len(instruction_str)):
        # print(start, barcode[start:start + len(instruction_str)], instruction_str)
        if not all(b == i or b == '?' for b, i in zip(barcode[start:start + len(instruction_str)], instruction_str)):
            result = False
            break
    return result

def calc_instructions(barcode):
    if barcode.count('?') == len(barcode): return 1 # just ????
    if len(set(barcode)) == 2 and barcode.count('?') > 0: return 1 # ??? and some other color

    #extract all unique colors from the barcode
    colors = set(barcode.replace('?', ''))

    for i in range(len(colors), len(barcode) + 1): #generating combinations from colors, from minimum length to length of barcode
        #looping through all combinations of colors of length i
        for combination in list(itertools.product(colors, repeat=i)):
            if is_valid_instruction(barcode, combination):
                return len(combination)
            
    return None # shouldn't reach it

# print(sum(calc_instructions(barcode) for barcode in barcodes))

# Part 2
barcodes = open('input.txt').read().strip().replace('\n','')

color_ids = {}
encoded = bytearray(len(barcodes))
for index, color in enumerate(barcodes):
    if color != '?':
        if color not in color_ids: color_ids[color] = len(color_ids) + 1
        encoded[index] = color_ids[color]


for period in range(1, len(barcodes)):
    seen = bytearray(period)
    for index, color_id in enumerate(encoded):
        if color_id:
            remainder = index % period
            previous = seen[remainder]
            if previous and previous != color_id:
                break
            seen[remainder] = color_id
    else:
        print(period) # Result here
        break


# example = ['L68', 'L30', 'R48', 'L5', 'R60', 'L55', 'L1', 'L99', 'R14', 'L82']
# example = ['R1000']

with open('day 1/input_day1.txt', 'r') as file:
    input_array = [line.strip() for line in file]

start = 50
wraparounds = 0
combo_range = 100

for i in input_array:
    direction = i[0]
    turns = int(i[1:])

    if direction == 'L':
        wraparounds += ((combo_range - start) % combo_range + turns) // combo_range
        start = (start - turns) % combo_range

    elif direction == 'R':
        wraparounds += (start + turns) // combo_range
        start = (start + turns) % combo_range

print(wraparounds)
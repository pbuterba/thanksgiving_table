# Read measured dimensions
dimension_file = open('Table Dimensions.txt', 'r')
dimension_data = dimension_file.readlines()
dimension_file.close()

dimensions = []

# Extract numbers from data
for line in dimension_data:
    dimensions.append(float(line.split()[len(line.split()) - 1]))

# Define dimension variables
x1 = dimensions[0]
y1 = dimensions[1]
x2 = dimensions[2]
y2 = dimensions[3]
d = dimensions[4]

# Constant place variables
PLACE_PER_LONG_SIDE = 4
PLACE_PER_SHORT_SIDE = 2

# Calculate spacing
x1_space = x1 - (d * PLACE_PER_LONG_SIDE)
sx1 = int(x1_space/(PLACE_PER_LONG_SIDE + 1))
ex1 = sx1 + (x1_space - (sx1 * (PLACE_PER_LONG_SIDE + 1)))/2
y1_space = y1 - (d * PLACE_PER_SHORT_SIDE)
sy1 = int(y1_space/(PLACE_PER_SHORT_SIDE + 1))
ey1 = sy1 + (y1_space - (sy1 * (PLACE_PER_SHORT_SIDE + 1)))/2

x2_space = x2 - (d * PLACE_PER_LONG_SIDE)
sx2 = int(x2_space/(PLACE_PER_LONG_SIDE + 1))
ex2 = sx2 + ((x2_space - (sx2 * (PLACE_PER_LONG_SIDE + 1)))/2)
y2_space = y2 - (d * PLACE_PER_SHORT_SIDE)
sy2 = int(y2_space/(PLACE_PER_SHORT_SIDE + 1))
ey2 = sy2 + (y2_space - (sy2 * (PLACE_PER_SHORT_SIDE + 1)))/2

# Write dimensions to file
spacing_file = open('Spacing.txt', 'w')
spacing_file.write(f'Space between plates on Table 1 long side: {sx1} inches\n')
spacing_file.write(f'Space on ends of Table 1 long side: {ex1} inches\n')
spacing_file.write(f'Space between plates on Table 1 short side: {sy1} inches\n')
spacing_file.write(f'Space on ends of Table 1 short side: {ey1} inches\n')
spacing_file.write(f'Space between plates on Table 2 long side: {sx2} inches\n')
spacing_file.write(f'Space on ends of Table 2 long side: {ex2} inches\n')
spacing_file.write(f'Space between plates on Table 2 short side: {sy2} inches\n')
spacing_file.write(f'Space on ends of Table 2 short side: {ey2} inches\n')
spacing_file.close()

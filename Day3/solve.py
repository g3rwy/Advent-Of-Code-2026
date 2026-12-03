from itertools import combinations

# grid = """
# #######
# #######
# #######
# #######
# #######
# #######
# #######
# """.strip()




grid = open("input.txt").read().strip()

#Process the grid into list of trees
trees = []
for y, line in enumerate(grid.splitlines()):
    for x,tree in enumerate(line):
        if tree == "#":
            trees.append((x,y))

def find_tree(x,y,ignore=[]):
    for t in trees:
        if t[0] == x and t[1] == y and t not in ignore:
            return (t[0], t[1])
    return None

def manhattan_distance(p1, p2): #the simplest
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def count_squares(grid):
    points = trees
    points = list(points)
    point_set = set(points)
    found = 0

    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1:]:
            dx, dy = x2 - x1, y2 - y1

            # Rotate the side vector 90° in either direction.
            for rx, ry in ((-dy, dx), (dy, -dx)):
                if ((x1 + rx, y1 + ry) in point_set and
                    (x2 + rx, y2 + ry) in point_set):
                    found += 1

    # Each square is found once for each of its four sides.
    return found // 4


#Count all squares forming from trees
squares = 0
for i,t in enumerate(trees):
    break
    left_top_x, left_top_y = t
    max_offset = len(grid.splitlines()[0]) - 1
    #Part 1 (non rotated squares)
    for corner in trees[i+1:]:
        #only in part 1 if(corner[1] != left_top_y): break
        right_top_x, right_top_y = corner
        
        # Part 1
        length = manhattan_distance(t, corner) 

        if find_tree(left_top_x, left_top_y + length, [t, corner]) and find_tree(right_top_x, right_top_y + length, [t, corner]) and left_top_y == right_top_y:
            squares += 1
        # continue
        #Part 2 (rotated squares)
        offset = right_top_y - left_top_y
        if offset > max_offset or offset == 0: continue
        right_bottom_cornr = find_tree(right_top_x - offset, right_top_y + length - offset, [t, corner])
        left_bottom_cornr = find_tree(left_top_x - offset, left_top_y + length - offset, [t, corner])
        points = [t, corner, right_bottom_cornr, left_bottom_cornr]

        if (right_bottom_cornr and left_bottom_cornr
            and (len(points) == len(set(points)))): # Right bottom corner
            # print(f"Found square: {t} {corner} {(left_top_x, left_top_y + length)} {(right_top_x, right_top_y + length)}")
            squares += 1


# print(squares)
print(count_squares(grid))
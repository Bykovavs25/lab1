def print_graph():
    height = 10
    
    print("y")
    print("↑")
    
    for y in range(height, 0, -1):
        current_y = y / 2
        x_pos = int(current_y * 2)
        
        line = f"{current_y:3.1f} ┤"
        for x in range(10):
            if x == x_pos:
                line += "•"
            else:
                line += " "
        
        if x_pos <= 9:
            line += f" ({x_pos},{current_y:.1f})"
        print(line)
    
    print("0.0 ┼──────────→ x")
    print("    0 1 2 3 4 5 6 7 8 9")

if __name__ == "__main__":
    print_graph()

def print_percentage_diagram():
    with open('sequence.txt', 'r') as file:
        numbers = [float(line.strip()) for line in file]
    
    filtered_numbers = [n for n in numbers if (5 <= n <= 10) or (-10 <= n <= -5)]
    
    total = len(filtered_numbers)
    positive_count = len([n for n in filtered_numbers if n > 0])
    negative_count = len([n for n in filtered_numbers if n < 0])
    
    positive_percent = (positive_count / total) * 100 if total > 0 else 0
    negative_percent = (negative_count / total) * 100 if total > 0 else 0
    
    print("Диаграмма процентного соотношения:")
    print("=" * 40)
    
    print(f"Положительные числа (5-10): {positive_percent:.1f}%")
    print("▓" * int(positive_percent / 2))
    
    print(f"Отрицательные числа (-5 - -10): {negative_percent:.1f}%")
    print("░" * int(negative_percent / 2))
    
    print("=" * 40)
    print(f"Всего чисел: {total}")
    print(f"Положительные: {positive_count} | Отрицательные: {negative_count}")

if __name__ == "__main__":
    print_percentage_diagram()

def print_finland_flag():
    BLUE_BG = '\033[44m'
    WHITE_BG = '\033[47m'
    RESET = '\033[0m'
    
    height = 11
    width = 18
    
    for row in range(height):
        line = ""
        for col in range(width):
            in_horizontal = row >= 4 and row <= 6
            in_vertical = col >= 5 and col <= 7
            
            if in_horizontal or in_vertical:
                line += BLUE_BG + " " + RESET
            else:
                line += WHITE_BG + " " + RESET
        print(line)
    
    print(RESET)

if __name__ == "__main__":
    print_finland_flag()

def draw_line(offset=0, length=1):
    line = ' ' * length
    return ' ' * offset + '\033[4m' + line + '\033[0m'

def draw_circles():
    height = 16
    center = height // 2
    offset = height // 2
    step = 1
    length = height // 2
    
    for line in range(1, height):
        print(line)
        if line < center - (height // 5):
            print(draw_line(offset, length) + draw_line(offset - line, length))
            offset += step
            length -= step + 2
        elif line > center + (height // 5):
            if line < center + (height // 5) + 1:
                print(draw_line(offset, length) + draw_line(offset - (height - line + step), length - step))
            else:
                print(draw_line(offset, length) + draw_line(offset - (height - line + step), length))
            offset += step
            length -= step + 2
        else:
            print(draw_line(offset, length) + draw_line(0, length - step))

draw_circles()
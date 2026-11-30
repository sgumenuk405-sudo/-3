import math
from PIL import Image

WIDTH, HEIGHT = 960, 960
INPUT_FILE = "DS5.txt"
OUTPUT_FILE = "result_affine.png"
N = 5                       # остання цифра логіна
ANGLE_DEG = 10 * (N + 1)    # 60°
CX, CY = 480, 480           # центр обертання

def load_points(path):
    pts = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            p = line.split()
            if len(p) >= 2:
                pts.append((int(p[0]), int(p[1])))
    return pts

def mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

def build_matrix(angle_deg, cx, cy):
    a = math.radians(angle_deg)
    c, s = math.cos(a), math.sin(a)
    T_minus = [[1, 0, -cx], [0, 1, -cy], [0, 0, 1]]
    R = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
    T_plus = [[1, 0, cx], [0, 1, cy], [0, 0, 1]]
    return mat_mul(T_plus, mat_mul(R, T_minus))   # M = T(c) * R * T(-c)

def main():
    M = build_matrix(ANGLE_DEG, CX, CY)
    print("Результуюча матриця:")
    for row in M:
        print("  [" + ", ".join(f"{v:10.4f}" for v in row) + "]")

    points = load_points(INPUT_FILE)
    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    px = img.load()
    out = 0
    for x, y in points:
        nx = M[0][0] * x + M[0][1] * y + M[0][2]
        ny = M[1][0] * x + M[1][1] * y + M[1][2]
        ix, iy = round(nx), HEIGHT - 1 - round(ny)   # (0;0) внизу ліворуч, Y вгору
        if 0 <= ix < WIDTH and 0 <= iy < HEIGHT:
            px[ix, iy] = (0, 0, 255)
        else:
            out += 1
    img.save(OUTPUT_FILE)
    print(f"Точок: {len(points)}, поза полотном: {out}. Збережено: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()

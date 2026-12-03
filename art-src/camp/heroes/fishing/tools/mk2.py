# 왼쪽 선 자세 + 오른쪽 낚시 자세(격자 그대로)를 12배로: 낚싯대 지우기 입력.
import sys
from PIL import Image
n=sys.argv[1]
Image.open(f"g-fish-{n}-full.png").convert("RGB").resize((136*12,84*12),Image.NEAREST).save(f"in-sit-{n}.png")

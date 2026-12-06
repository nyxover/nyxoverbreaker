from PIL import Image, ImageDraw, ImageFont

W, H = 232, 228           # the splash's own size (drawn at x 4, y 12 on the 240 screen)
LOGO_ROW = 180            # the wordmark's first row: SPLASH_LOGO_ROW in app/ui/screen.c

icon = Image.open(r'C:\Users\buire\Pictures\WitcherAlien2.jpg.ico').convert('L')
icon = icon.point(lambda v: 255 - v)          # the firmware's screen is dark: the head white on black
head = icon.resize((192, 192), Image.NEAREST)  # 48 px -> 192: the pixels stay square, chunky on purpose

img = Image.new('L', (W, H), 0)
img.paste(head, ((W - 192) // 2, 2))

name = 'NYXOVERBREAKER'
font_path = 'loaf-breaker-git/base/assets/fonts/BarlowSemiCondensed-Bold.ttf'
size = 40
while size > 10:
    f = ImageFont.truetype(font_path, size)
    if f.getlength(name) <= W - 8:
        break
    size -= 1
f = ImageFont.truetype(font_path, size)
d = ImageDraw.Draw(img)
tw = f.getlength(name)
bbox = d.textbbox((0, 0), name, font=f)
d.text(((W - tw) / 2 - bbox[0], LOGO_ROW - bbox[1]), name, font=f, fill=255)
print('size', size, 'width', tw, 'logo rows', bbox[3] - bbox[1])

img.save(r'H:\MAO\vibeCode\FM1\nyxoverLoafBReaker\loaf-breaker-git\art\nyxoverbreaker.png')
print('saved', img.size)

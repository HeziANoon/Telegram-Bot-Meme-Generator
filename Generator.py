import random
from PIL import Image, ImageDraw, ImageFont
from urllib.request import urlopen
from io import BytesIO

MEME_TEMPLATES = [
    'https://i.ibb.co/pB26zwcz/mem10.jpg',
    'https://i.ibb.co/zhzFppzK/mem9.jpg',
    'https://i.ibb.co/QFQFChBY/mem8.jpg',
    'https://i.ibb.co/5g1gJTST/mem7.jpg',
    'https://i.ibb.co/pvtGVM6B/mem6.jpg',
    'https://i.ibb.co/FbFJKCJn/mem5.jpg',
    'https://i.ibb.co/Ps6NGYky/mem4.jpg',
    'https://i.ibb.co/YF2hDWtm/mem3.jpg',
    'https://i.ibb.co/4wffrk7w/mem2.jpg',
    'https://i.ibb.co/LD5Ym6cQ/mem1.jpg',
    'https://i.ibb.co/60kPM9mk/8567a1f2dd7594d5ffb2045fec0a14dc.jpg',
    'https://i.ibb.co/DDhQpcNG/c874525eb35ca3c3443bf2f46d12ca02.jpg',
    'https://i.ibb.co/kVK3rx9X/00cad210bcce0c6b27c44f06c83fc87b.jpg',
    'https://i.ibb.co/y9QXqG8/22dd67fd800bb4cb0fe47b6854d0988f.jpg',
    'https://i.ibb.co/DPGfpDJw/86a11913a025fb6f2cdb9755ac78eff8.jpg',
    'https://i.ibb.co/DD6vnZwt/f3a2c3a97758f9206cb9c16981881ba5.jpg',
    'https://i.ibb.co/yFvFfr6B/945bb5aab4d0afb00e71bbe39944f5bd.jpg',
    'https://i.ibb.co/Kx2vMm6f/e7680975e0907148e3df5f10a89ef996.jpg',
    'https://i.ibb.co/hxTPzGkC/f95c7643d3290fa852182f0cba4ba89e.jpg',
    'https://i.ibb.co/TxDFB5bg/a4383b6c07878c2fe577241860204f53.jpg',
    'https://i.ibb.co/WWFybWZ7/930952e070704166f51dad1c6d0ad4cf.jpg',
    'https://i.ibb.co/270k6QYN/73046732e2ec59279124b0f5a6999ad9.jpg',
    'https://i.ibb.co/w5Bxdyh/167602f6e346455c9779bf2f7751bd4b.jpg',
    'https://i.ibb.co/hJKCHhvt/18e9f0570c0782a16e089977ab2a7d74.jpg',
    'https://i.ibb.co/yn6ZHbxL/0b2ec2ab1687fa208c37ef779c38ad8d.jpg',
    'https://i.ibb.co/VWFnmVLk/6ea449b509cf5ef9da15d30ef8202daa.jpg',
    'https://i.ibb.co/TDSG6Xgt/2f13eacacf156a6103078adb7102ad33.jpg',
    'https://i.ibb.co/hJWH965k/14024aee2e4243206823ca050bdac3b4.jpg',
    'https://i.ibb.co/2wRPHMS/be98c16d9a82797a28cacb66440cf3e6.jpg',
    'https://i.ibb.co/JWMy0jP0/10691eb4709bcd5d8d3b17b031787164.jpg',
    'https://i.ibb.co/Kphsmzpc/c3e209decc7223329719f17a5d2560b7.jpg',
    'https://i.ibb.co/x8KK9ZNG/47370472196bb5991d280b5a00e5fc6c.jpg',
    'https://i.ibb.co/WWyMWDhj/9653f749c03eb888c0dde626b925437b.jpg',
    'https://i.ibb.co/zTYTq7K8/663058ddd939be40d188d4189e819159.jpg',
    'https://i.ibb.co/95jPCnR/e1cd9c4b6fe63fd288834338f320c02b.jpg',
    'https://i.ibb.co/HTSgmR4k/82cfcfff8b8a1e71d50d00f47aa6800c.jpg',
    'https://i.ibb.co/gLfwBC6y/242c4fc098cfb224337b8b743fc97f89.jpg',
    'https://i.ibb.co/RTVyWpjT/1f333586378b748f2b0876dce6fe7edd.jpg',
    'https://i.ibb.co/wrZ4p56X/1cfdeeeaff94812b893e8000b992b472.jpg',
    'https://i.ibb.co/PZPFyBBm/550a58d067260b05e3076c22d9d418c5.jpg',
    'https://i.ibb.co/4ZWRMXGt/46174e8a789d44da8e903d59c2787281.jpg',
    'https://i.ibb.co/tpL3wvNB/2236a8a546f5fbc1163ae744cd75172e.jpg'
]

# Select random meme
def random_template():
    return random.choice(MEME_TEMPLATES)

# Download file from database
def download_file():
    url = random_template()
    response = urlopen(url)
    image_data = BytesIO(response.read())
    image = Image.open(image_data)
    return image

# Function split text into lines
def split_text_into_lines(text, max_width_line, font):
    words = text.split()
    lines = []
    current_line = []
    for word in words:
        test_line = ' '.join(current_line + [word])
        if  font.getlength(test_line) <= max_width_line:
            current_line.append(word)
        else:
                if current_line:
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    # Split word, if it's more tham maximum width line
                    lines.append(word)
                    current_line = []
    if current_line:
        lines.append(' '.join(current_line))
    return lines

# Coordinates of text
def calculate_text_position(lines, image, font, padding, line_spacing):
    ascent, descent = font.getmetrics()
    line_height = ascent + descent

    text_height = (line_height * len(lines)) + (line_spacing * (len(lines) - 1))

    start_y = image.height - text_height - padding

    positions = []
    current_y = start_y

    for line in lines:
        line_width = font.getlength(line)
        x = int((image.width - line_width) / 2)

        positions.append((x, current_y))
        current_y += line_height + line_spacing
    return positions

# Bot's main function
def create_meme(text, output_path, padding = 20, line_spacing = 10):

    image = download_file() # Open image

    # Check image
    if image is None:
        print('Не удалось загрузить изображение')
        return

    font_size = max(image.height // 20, 20)  # минимум 20px
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()  # fallback

    max_width = image.width - padding * 2
    lines = split_text_into_lines(text, max_width, font) # Split text into lines

    coordinates = calculate_text_position(lines, image, font, padding, line_spacing) # Got position of text

    # Print text on image
    draw = ImageDraw.Draw(image)
    for i, (x, y) in enumerate(coordinates):
        draw.text(
            (x, y),
            lines[i],
            fill=(255, 255, 255),
            font=font,
            stroke_width=2,
            stroke_fill=(0, 0, 0)
        )
    # Save image
    image.save(output_path)

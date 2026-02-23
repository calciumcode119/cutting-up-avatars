from PIL import Image

image = Image.open("image.jpg")
rgb_image = image.convert("RGB")
red, green, blue = rgb_image.split()

coordinates_left_red = (64, 0, red.width, red.height)
coordinates_middle_red = (32, 0, red.width - 32, red.height)
coordinates_right_blue = (0, 0, blue.width - 64, blue.height)
coordinates_middle_blue = (32, 0, blue.width - 32, blue.height)
coordinates_green = (32, 0, green.width - 32, green.height)

red_left = red.crop(coordinates_left_red)
red_middle = red.crop(coordinates_middle_red)
red_blended = Image.blend(red_left, red_middle, 0.5)

green_cropped = green.crop(coordinates_green)

blue_right = blue.crop(coordinates_right_blue)
blue_middle = blue.crop(coordinates_middle_blue)
blue_blended = Image.blend(blue_right, blue_middle, 0.5)

new_image = Image.merge("RGB", (red_blended, green_cropped, blue_blended))
new_image.save("new_image.jpg")
new_image.thumbnail((80, 80))
new_image.save("new_image_resized.jpg")
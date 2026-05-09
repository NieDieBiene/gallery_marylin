from PIL import Image

image = Image.open("monro_origin.jpg")
image_r1, image_g1, image_b1 = image.split()

dislocation = 96
left_shift_coordinates = (dislocation, 0, image.width, image.height)
left_right_coordinates = (dislocation/2, 0, image.width - dislocation/2, image.height)
right_shift_coordinates = (0, 0, image.width - dislocation, image.height)

r_cropped_from_left = image_r1.crop(left_shift_coordinates)
r_cropped_both = image_r1.crop(left_right_coordinates)
blend_r = Image.blend(r_cropped_from_left, r_cropped_both, 0.4)

b_cropped_from_right = image_b1.crop(right_shift_coordinates)
b_cropped_both = image_b1.crop(left_right_coordinates)
blend_b = Image.blend(b_cropped_from_right, b_cropped_both, 0.4)

image_g = image_g1.crop(left_right_coordinates)

new_image = Image.merge("RGB", (blend_r, image_g, blend_b))
new_image.thumbnail((80,80))
new_image.save("ava.jpg")

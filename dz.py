import cv2
from PIL import Image

image_path = "cat.jpg"

cat_face_cascade = cv2.CascadeClassifier("haarcascade_frontalcatface_extended (1).xml")
image = cv2.imread(image_path)

cat_face = cat_face_cascade.detectMultiScale(image)


cat = Image.open(image_path)
glasses = Image.open("glasses.png")
glasses = glasses.convert("RGBA")
cat = cat.convert("RGBA")

print(cat_face)

for (x, y, w, h) in cat_face:
    glasses = glasses.resize((w, int(h/3)))
    cat.paste(glasses, (x, int(y+h/4)), glasses)
    cat.save("cat_with_glasses.png")
    cat_with_glasses = cv2.imread("cat_with_glasses.png")
    #cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 255), 3)
    cv2.imshow("cat", image)
    cv2.waitKey()
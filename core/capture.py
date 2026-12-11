import cv2


img = cv2.imread('image.jpg') 

# Если картинка не загрузилась, img будет равен None
if img is None:
    print("Ошибка загрузки файла")

# Показать изображение в окне
cv2.simshow('Window Name', img)

# ВАЖНО: waitKey ждет нажатия клавиши (0 = ждать бесконечно). 
# Без этой строки окно закроется мгновенно!
cv2.waitKey(0) 

# Закрыть все окна
cv2.destroyAllWindows()

# Сохранить изображение на диск
cv2.imwrite('new_image.jpg', img)
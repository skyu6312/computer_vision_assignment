import cv2

image = cv2.imread("sample.jpg")
if image is None:
    raise SystemExit("sample.jpg를 읽을 수 없습니다. 파일 위치와 이름을 확인하세요.")

hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
red_low = cv2.inRange(hsv, (0, 120, 70), (10, 255, 255))
red_high = cv2.inRange(hsv, (170, 120, 70), (179, 255, 255))
mask = cv2.bitwise_or(red_low, red_high)

result = cv2.bitwise_and(image, image, mask=mask)
cv2.imwrite("red_filtered.png", result)

height, width = mask.shape
print(f"중앙 픽셀 BGR: {image[height // 2, width // 2].tolist()}")
print(f"검출된 빨간색 픽셀: {cv2.countNonZero(mask):,} / {mask.size:,}")
#import cv2

#image = cv2.imread("sample.jpg")
#if image is None:
    #raise SystemExit("sample.jpg를 읽을 수 없습니다.")

#resized = cv2.resize(image, (224, 224))
#gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
#blurred = cv2.GaussianBlur(gray, (5, 5), 0)
#normalized = blurred.astype("float32") / 255.0

#print("이미지 크기:", normalized.shape)
#print("픽셀 값 범위:", normalized.min(), "~", normalized.max())



from pathlib import Path

import cv2

output_dir = Path("preprocessed_samples")
output_dir.mkdir(exist_ok=True)

object_boxes = {
    "sample1.jpg": (194, 215, 282, 223),
    "sample2.jpg": (82, 211, 177, 194),
    "sample3.jpg": (154, 218, 147, 95),
    "sample4.jpg": (111, 186, 379, 145),
    "sample5.jpg": (122, 259, 305, 253),
    "sample7.jpg": (225, 225, 50, 50)
}

for number in range(1, 6):
    filename = f"sample{number}.jpg"
    image = cv2.imread(filename)
    if image is None:
        raise SystemExit(f"{filename}을 읽을 수 없습니다. 파일 이름과 위치를 확인하세요.")
    
    original_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    mean_brightness = original_gray.mean()
    if mean_brightness < 40:
        print(f"제외: {filename} (평균 밝기 {mean_brightness:.1f}, 기준 40 미만)")
        continue

    box = object_boxes.get(filename)
    if box is None:
        raise SystemExit(f"{filename}의 객체 위치를 object_boxes에 추가하세요.")

    _, _, box_width, box_height = box
    height, width = image.shape[:2]
    object_ratio = (box_width * box_height) / (width * height)

    if object_ratio < 0.05:
        print(f"제외: {filename} (객체 영역 {object_ratio:.1%}, 기준 5% 미만)")
        continue

    image = cv2.resize(image, (224, 224))

    if number == 3:
        image = cv2.flip(image, 1)
    elif number == 4:
        rotation = cv2.getRotationMatrix2D((112, 112), 15, 1.0)
        image = cv2.warpAffine(image, rotation, (224, 224), borderMode=cv2.BORDER_REFLECT)
    elif number == 5:
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        hsv[:, :, 0] = (hsv[:, :, 0].astype("int16") + 12) % 180
        image = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    normalized = blurred.astype("float32") / 255.0

    output_path = output_dir / f"processed_{number}.png"
    # 일반적인 8비트 PNG로 저장하려고 픽셀 값을 다시 0~255로 바꾼다.
    pixels = (normalized * 255).round().astype("uint8")
    if not cv2.imwrite(str(output_path), pixels):
        raise SystemExit(f"{output_path}에 저장하지 못했습니다.")
    print(f"저장 완료: {output_path}")
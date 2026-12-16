"""اجرای نمونه آموزشی تفکیک تصویر بر اساس رنگ غالب."""
from pathlib import Path
from classifier import classify_image

def main():
    # مسیر تصویر ورودی را از کاربر می‌گیریم
    image_path = input("مسیر تصویر را وارد کنید: ").strip()
    if not Path(image_path).is_file():
        print("فایل پیدا نشد؛ مسیر را بررسی کنید.")
        return
    category, color = classify_image(image_path)
    print(f"رنگ غالب: {color}")
    print(f"دسته پیشنهادی آموزشی: {category}")

if __name__ == "__main__":
    main()

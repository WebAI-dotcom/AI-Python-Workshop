"""ابزارهای ساده تحلیل رنگ تصویر؛ مناسب آموزش مفاهیم اولیه."""
from PIL import Image

def classify_image(image_path):
    # تصویر را کوچک می‌کنیم تا محاسبه سریع‌تر شود
    image = Image.open(image_path).convert("RGB")
    image.thumbnail((100, 100))
    pixels = list(image.getdata())
    red = sum(pixel[0] for pixel in pixels) / len(pixels)
    green = sum(pixel[1] for pixel in pixels) / len(pixels)
    blue = sum(pixel[2] for pixel in pixels) / len(pixels)

    # رنگ غالب را با مقایسه میانگین کانال‌ها تخمین می‌زنیم
    means = {"قرمز": red, "سبز": green, "آبی": blue}
    dominant = max(means, key=means.get)

    # دسته‌بندی زیر صرفاً نمایشی است؛ رنگ به تنهایی نوع زباله را مشخص نمی‌کند
    labels = {"قرمز": "نیازمند بررسی", "سبز": "احتمالاً پسماند تر/طبیعی",
              "آبی": "احتمالاً کاغذ یا پلاستیک؛ نیازمند بررسی"}
    return labels[dominant], dominant

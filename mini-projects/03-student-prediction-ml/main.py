from model import train_model

def main():
    model, error = train_model()
    try:
        hours = float(input('چند ساعت تمرین فرضی؟ '))
        if not 0 <= hours <= 10: raise ValueError
    except ValueError:
        print('لطفاً عددی بین صفر تا ده وارد کنید.'); return
    print(f'امتیاز تخمینی در داده نمونه: {model.predict([[hours]])[0]:.1f}')
    print(f'میانگین خطای آزمون مدل: {error:.1f}')
    print('داده‌ها ساختگی‌اند؛ این نتیجه ارزیابی واقعی نیست.')

if __name__ == '__main__': main()

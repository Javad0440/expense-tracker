# Expense Tracker

یک برنامه‌ی ساده‌ی مدیریت درآمد و هزینه که با Python و به صورت Command-Line ساخته شده است.

> **هدف اصلی این پروژه یادگیری است.**
> این پروژه با هدف تمرین معماری نرم‌افزار، تست‌نویسی، Clean Code و تکنیک‌های رایج مهندسی نرم‌افزار در قالب یک پروژه‌ی کوچک ساخته شده است.

## اهداف آموزشی

هدف اصلی پروژه، یادگیری و تمرین مفاهیم زیر بود:

- **Layered Architecture** — جداسازی مسئولیت‌های Domain، Application، Infrastructure و Presentation.
- **Repository Pattern** — جدا کردن منطق برنامه از نحوه‌ی ذخیره‌سازی اطلاعات.
- **Dependency Injection** — تزریق Repository به Use Caseها.
- **Abstraction** — تعریف `TransactionRepository` به جای وابستگی مستقیم Application به JSON.
- **Fake Repository** — تست کردن منطق Application بدون وابستگی به Repository واقعی.
- **Custom Exceptions** — ساخت خطاهای اختصاصی و معنادار برای برنامه.
- **Unit Testing** — نوشتن تست با `pytest`.
- **Logging** — ثبت رویدادها و خطاهای برنامه.
- **Configuration** — مدیریت تنظیمات با Environment Variables و `.env`.
- **Refactoring** — بهبود ساختار کد بدون تغییر رفتار آن.
- **Code Coverage** — بررسی میزان پوشش کد توسط تست‌ها.

پروژه عمداً ساده نگه داشته شده تا یادگیری و پیاده‌سازی این مفاهیم بدون پیچیدگی یک پروژه‌ی بزرگ امکان‌پذیر باشد.

## امکانات

- اضافه کردن درآمد و هزینه
- دریافت تراکنش با ID
- نمایش تمام تراکنش‌ها
- حذف تراکنش
- ذخیره‌سازی در فایل JSON
- اعتبارسنجی ورودی‌ها
- Custom Exceptions
- Logging
- Configuration با Environment Variables

## معماری

پروژه از یک معماری لایه‌ای با الهام از اصول Clean Architecture استفاده می‌کند.

```text
expense-tracker/
│
├── data/
│   └── db.example.json
│
├── src/
│   ├── domain/
│   │   └── transaction.py
│   │
│   ├── application/
│   │   ├── exceptions/
│   │   ├── repositories/
│   │   └── use_cases/
│   │
│   ├── infrastructure/
│   │   └── repositories/
│   │
│   ├── presentation/
│   │   └── cli.py
│   │
│   └── config/
│
├── tests/
├── .env.example
├── main.py
└── requirements.txt
```

### Domain

شامل Entity اصلی یعنی `Transaction` و قوانین مربوط به اعتبارسنجی آن است.

### Application

شامل Use Caseهای اصلی برنامه است:

```text
CreateTransaction
GetTransaction
GetAllTransactions
DeleteTransaction
```

همچنین abstraction مربوط به `TransactionRepository` در این لایه قرار دارد.

لایه‌ی Application مستقیماً به نحوه‌ی ذخیره‌سازی JSON وابسته نیست.

### Infrastructure

شامل پیاده‌سازی جزئیات خارجی برنامه است.

در حال حاضر `JsonTransactionRepository` مسئول ذخیره و بازیابی اطلاعات از فایل JSON است.

به دلیل استفاده از Repository abstraction، در آینده می‌توان Repository مربوط به JSON را با مثلاً PostgreSQL جایگزین کرد، بدون اینکه Use Caseها تغییر اساسی کنند.

### Presentation

شامل CLI است و مسئول تعامل با کاربر می‌باشد.

### Config

شامل تنظیمات برنامه مانند مسیر دیتابیس و تنظیمات Logging است.

## Repository و تست‌نویسی

استفاده از Repository abstraction باعث شده تست کردن Application Layer ساده‌تر شود.

برای تست Application Layer از `FakeTransactionRepository` استفاده شده است:

```text
Application Use Case
        │
        ▼
TransactionRepository
        │
        ▼
FakeTransactionRepository
```

به این شکل منطق Application بدون وابستگی به Repository واقعی و فایل JSON تست می‌شود.

## CLI

برنامه دارای یک رابط خط فرمان ساده است:

```text
================================
        Expense Tracker
================================

1. Add transaction
2. Get transaction
3. Get all transactions
4. Delete transaction
5. Exit
```

هر تراکنش شامل موارد زیر است:

- ID
- Type
- Amount
- Category
- Description
- Date

## تست

تست‌ها با `pytest` نوشته شده‌اند.

```bash
python -m pytest
```

نتیجه فعلی:

```text
28 passed
```

برای بررسی Code Coverage:

```bash
python -m pytest --cov=src
```

## نصب و اجرا

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

سپس `.env` را بر اساس `.env.example` ایجاد کرده و برنامه را اجرا کنید:

```bash
python main.py
```

## تکنولوژی‌ها

- Python
- pytest
- pytest-cov
- python-dotenv
- JSON
- Python Logging

## بهبودهای آینده

برخی قابلیت‌هایی که می‌توان در آینده اضافه کرد:

- جایگزین کردن JSON با PostgreSQL
- اضافه کردن تست برای CLI
- امکان ویرایش تراکنش‌ها
- فیلتر و گزارش‌گیری
- اضافه کردن رابط وب

---

[🇬🇧 English](README.md)

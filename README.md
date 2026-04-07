# Telegram Bot Template (aiogram)

## 1. Create a bot and get a token

1. Open Telegram
2. Search for @BotFather
3. Send:
   /start
4. Then:
   /newbot
5. Set name and username
6. Copy your token and paste it:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
```

---

## 2. Project structure

```
project/
│
├── bot.py
└── files/
    ├── main.png
    ├── service1.png
    ├── service2.png
    └── service3.png
```

---

## 3. Where to put images

Put all images into:

```
files/
```

Example:

```python
img_main = FSInputFile("files/main.png")
```

---

## 4. Change button text

Edit here:

```python
InlineKeyboardButton(text="Service 1", callback_data="btn1")
```

---

## 5. Change descriptions

Edit captions:

```python
caption="Service 1 description"
```

---

## 6. Add your contact link

```python
InlineKeyboardButton(
    text="Contact",
    url="https://t.me/your_username"
)
```

---

## 7. Run the bot

Install dependencies:

```
pip install aiogram
```

Run:

```
python bot.py
```

---

## 8. Add a new service

1. Add a button
2. Add an image
3. Create handler:

```python
@dp.callback_query(F.data == "btn4")
async def service4(callback):
    ...
```

---

Done. This is a simple reusable template.

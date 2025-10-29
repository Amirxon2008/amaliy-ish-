# # # from telebot import TeleBot
# # from telebot import types

# # token = "7948452348:AAFjvH5pS2DOtTKwp2xzG2_l_tmVeCZaz0Q"

# # bot = TeleBot(token)

# # @bot.message_handler(commands="start")
# # def start(message):
# #     chat_id = message.chat.id
# #     # keyboards = types.ReplyKeyboardMarkup(resize_keyboard=True)
# #     # ozod = types.KeyboardButton(text="Ozodbek")
# #     # btn_Salom = types.KeyboardButton(text="Salom")
# #     # keyboards.add(btn_Salom, ozod)
# #     markub = types.InlineKeyboardMarkup()
# #     Amirxon = types.InlineKeyboardButton("Amirxon", url="https://t.me/amirxon092009")
# #     markub.add(Amirxon)
# #     bot.send_message(chat_id, "Assalom aleykum", reply_markup=markub)
# #     # bot.register_next_step_handler(message, show_inline)


# # bot.polling(none_stop=True)


# from telebot import TeleBot
# from keyboard import *

# token = "7948452348:AAFjvH5pS2DOtTKwp2xzG2_l_tmVeCZaz0Q"

# bot = TeleBot(token)

# @bot.message_handler(commands="start")
# def start(message):
#     chat_id = message.chat.id
#     bot.send_message(chat_id, "Assalomu aleykum", reply_markup=general_languange())
    


# from bs4 import BeautifulSoup
# import requests

# url = "https://olcha.uz/ru/popular/televizory-audio-i-videotekhnika"

# headers = {
#     "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
# }

# sorov = requests.get(url, headers=headers)
# data = sorov.text

# def request_to_site(product_list):
#     soup = BeautifulSoup(data, "html.parser")
#     main_block = soup.find("div", class_="all-products-catalog__content")
#     block = main_block.find_all("div", class_="product-card _big _slider")
#     print(block)
#     # for product in block:
#     #     image = product.find("img", class_="img-fluid")["data-src"]
#     #     product_name = product.find("span", class_="product__item__info-title").get_text()
#     #     product_price = product.find("span", class_="product__item-price").get_text()
#     #     product_credit = product.find("div", class_="installment__price").get_text()
#     #     product_list.append({
#     #         "Kampyuter_nomi": product_name,
#     #         "Image": image,
#     #         "Kampyuter_narxi": product_price,
#     #         "Kredit": product_credit
#     #     })

#     return product_list
# print(request_to_site([]))
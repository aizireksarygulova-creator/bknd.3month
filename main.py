import flet as ft 
from datetime import datetime


def main(page: ft.Page):
    page.title = 'ДЗ 2-3'
    page.theme_mode = ft.ThemeMode.LIGHT
    text_hello = ft.Text(value='Hello world')

    def text_name(_):
        # print(name_input.label)
        name = name_input.value.strip()

        if name:
            now = datetime.now()
            time_str = now.strftime("%Y:%m:%d - %H:%M:%S")
            text_hello.color = None
            text_hello.value = f"{time_str} - Привет, {name}!"
            name_input.value = ""
        else:
            text_hello.value = "Введите имя!"
            text_hello.color = ft.Colors.RED

        page.update()

    elevated_button = ft.ElevatedButton('send', on_click=text_name, icon=ft.Icons.SEARCH, color=ft.Colors.RED, icon_color=ft.Colors.BLACK)

    name_input = ft.TextField(label='Введите что-нибудь', on_submit=text_name)

    def thememode_button(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK


    thememode_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=thememode_button)

    # добавление на страницу
    page.add(text_hello, name_input, elevated_button, thememode_button)


ft.app(target=main)
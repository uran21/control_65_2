import flet as ft
from db import main_db


def main_page(page: ft.Page):
    page.title = 'Список покупок'
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column(spacing=20, scroll=ft.ScrollMode.AUTO, expand=True)
    filter_type = 'all'

    def load_products():
        product_list.controls.clear()
        for product_id, product, completed in main_db.get_products(filter_type):
            product_list.controls.append(
                view_product(product_id=product_id, product_text=product, completed=completed)
            )
        page.update()

    def view_product(product_id, product_text, completed=None):
        product_field = ft.TextField(value=product_text, expand=True, read_only=True)

        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_product(product_id, e.control.value),
        )

        def save_edit(_):
            main_db.update_product(product_id=product_id, new_product=product_field.value)
            product_field.read_only = True
            page.update()

        def enable_edit(_):
            product_field.read_only = not product_field.read_only
            page.update()

        def click_delete(_):
            main_db.delete_product(product_id=product_id)
            load_products()

        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_edit)
        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)
        delete_button = ft.IconButton(icon=ft.Icons.DELETE_FOREVER, icon_color=ft.Colors.RED_400, on_click=click_delete)

        return ft.Row([
            checkbox,
            product_field,
            edit_button,
            save_button,
            delete_button,
        ])

    def toggle_product(product_id, is_completed):
        main_db.update_product(product_id=product_id, completed=int(is_completed))
        load_products()

    def add_product_flet(_):
        if product_input.value:
            product_text = product_input.value.strip()
            main_db.add_product(product=product_text)
            product_input.value = None
            load_products()

    product_input = ft.TextField(label='Введите товар', on_submit=add_product_flet, expand=True)
    add_button = ft.IconButton(icon=ft.Icons.ADD_CIRCLE, on_click=add_product_flet)

    input_row = ft.Row([product_input, add_button])

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_products()

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все',  on_click=lambda e: set_filter('all')),
        ft.ElevatedButton('Некупленные',    on_click=lambda e: set_filter('uncompleted')),
        ft.ElevatedButton('Купленные ✅',   on_click=lambda e: set_filter('completed')),
    ], alignment=ft.MainAxisAlignment.SPACE_AROUND)

    page.add(input_row, filter_buttons, product_list)
    load_products()


if __name__ == '__main__':
    main_db.init_db()
    ft.app(main_page)
# Визуальная кастомизация центрального парка для сцены с Джулией.
# Все PNG-слои должны иметь размер 1920x1080 и прозрачный фон.

image park_halloween_base = Transform("park_halloween_base.png", size=(config.screen_width, config.screen_height))


screen park_decoration_picker(category_title, category_hint, options, selected_layers, step_number, total_steps):
    modal True
    zorder 200
    default option_index = 0

    # Базовый парк + уже подтверждённые решения + текущий вариант.
    add "park_halloween_base"

    for layer_file in selected_layers:
        add Transform(layer_file, size=(config.screen_width, config.screen_height))

    if options[option_index]["image"] is not None:
        add Transform(options[option_index]["image"], size=(config.screen_width, config.screen_height))

    # Стрелки работают и мышью, и клавиатурой.
    key "K_LEFT" action SetScreenVariable("option_index", (option_index - 1) % len(options))
    key "K_RIGHT" action SetScreenVariable("option_index", (option_index + 1) % len(options))
    key "K_RETURN" action Return(option_index)
    key "K_KP_ENTER" action Return(option_index)
    key "K_ESCAPE" action Return(None)

    frame:
        xalign 0.5
        yalign 1.0
        yoffset -22
        xsize 1480
        ysize 226
        padding (30, 18)
        background Solid("#091522E8")

        vbox:
            spacing 7

            hbox:
                xfill True
                text category_title:
                    font gui.interface_text_font
                    size 31
                    color "#F0E7D7"
                null width 30
                text "ЭЛЕМЕНТ [step_number] / [total_steps]":
                    font gui.interface_text_font
                    size 20
                    color "#B2C0CC"
                    yalign 0.5

            text category_hint:
                font gui.interface_text_font
                size 19
                color "#C2CBD2"
                ymaximum 30

            hbox:
                xfill True
                yalign 0.5
                spacing 22

                button:
                    xsize 62
                    ysize 56
                    background Solid("#1D3042")
                    hover_background Solid("#344C61")
                    action SetScreenVariable("option_index", (option_index - 1) % len(options))
                    text "‹":
                        font gui.interface_text_font
                        size 54
                        color "#E6C28E"
                        xalign 0.5
                        yalign 0.5

                vbox:
                    xfill True
                    yalign 0.5
                    spacing 1
                    text options[option_index]["name"]:
                        font gui.interface_text_font
                        size 27
                        color "#F2C98F"
                    text options[option_index]["description"]:
                        font gui.interface_text_font
                        size 18
                        color "#D3D9DE"
                        ymaximum 28

                button:
                    xsize 62
                    ysize 56
                    background Solid("#1D3042")
                    hover_background Solid("#344C61")
                    action SetScreenVariable("option_index", (option_index + 1) % len(options))
                    text "›":
                        font gui.interface_text_font
                        size 54
                        color "#E6C28E"
                        xalign 0.5
                        yalign 0.5

            hbox:
                xfill True
                yalign 0.5
                spacing 16

                text "ВАРИАНТ [option_index + 1] ИЗ [len(options)]":
                    font gui.interface_text_font
                    size 17
                    color "#9FAFBC"
                    yalign 0.5

                null

                textbutton "ПРОПУСТИТЬ":
                    action Return(None)
                    background Solid("#263747")
                    hover_background Solid("#3A4B5A")
                    xpadding 20
                    ypadding 8
                    text_font gui.interface_text_font
                    text_size 18
                    text_color "#D2D9DF"
                    text_hover_color "#FFFFFF"

                textbutton "ОСТАВИТЬ ТАК":
                    action Return(option_index)
                    background Solid("#805B35")
                    hover_background Solid("#A47643")
                    xpadding 24
                    ypadding 8
                    text_font gui.interface_text_font
                    text_size 19
                    text_color "#FFF4E4"
                    text_hover_color "#FFFFFF"


screen park_decoration_finished(selected_layers):
    modal True
    zorder 200

    add "park_halloween_base"
    for layer_file in selected_layers:
        add Transform(layer_file, size=(config.screen_width, config.screen_height))

    key "K_RETURN" action Return()
    key "K_KP_ENTER" action Return()

    frame:
        xalign 0.5
        yalign 1.0
        yoffset -24
        xsize 1050
        ysize 142
        padding (30, 18)
        background Solid("#091522E8")

        vbox:
            xalign 0.5
            spacing 10
            text "ПАРК ГОТОВ К ПРАЗДНИКУ":
                font gui.interface_text_font
                size 30
                color "#F0E7D7"
                xalign 0.5
            text "Все выбранные украшения собраны в одной композиции.":
                font gui.interface_text_font
                size 19
                color "#C2CBD2"
                xalign 0.5
            textbutton "ЗАВЕРШИТЬ":
                action Return()
                xalign 0.5
                background Solid("#805B35")
                hover_background Solid("#A47643")
                xpadding 28
                ypadding 7
                text_font gui.interface_text_font
                text_size 19
                text_color "#FFF4E4"
                text_hover_color "#FFFFFF"

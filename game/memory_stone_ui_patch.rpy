# Memory Stone — внутренний интерфейс Ren'Py
# Подключать отдельным файлом в game/; screens.rpy заменять не нужно.
# Диалоговый экран say и внутриигровой экран choice намеренно не переопределяются.

init offset = 10

init python:
    # Компоновка сохранений под горизонтальные архивные карточки из набора Memory Stone.
    gui.file_slot_cols = 2
    gui.file_slot_rows = 3
    gui.slot_button_width = 600
    gui.slot_button_height = 180
    gui.slot_spacing = 14

    # Ползунки остаются стандартными интерактивными bar-компонентами Ren'Py.
    gui.slider_size = 54
    gui.slider_tile = False


################################################################################
## Стили Memory Stone
################################################################################

style ms_navigation_button is button:
    # Широкая кнопка, занимающая почти всю внутреннюю ширину панели.
    # Минимум/максимум фиксируют размер и не дают тексту сжать фон.
    xsize 385
    xminimum 385
    xmaximum 385
    ysize 96
    xalign 0.5
    padding (12, 0)
    background Frame("gui/memory_stone/buttons/navigation_[prefix_]background.png", Borders(38, 20, 38, 20), tile=False)

style ms_navigation_button_text is button_text:
    font gui.interface_text_font
    size 27
    color "#c2ccd8"
    hover_color "#f1f5fb"
    selected_color "#e4edf8"
    insensitive_color "#768292"
    xalign 0.5
    yalign 0.5
    text_align 0.5
    outlines [(1, "#07101b", 0, 1)]

style ms_aux_navigation_button is button:
    xsize 148
    ysize 34
    padding (4, 0)
    background None
    hover_background None

style ms_aux_navigation_button_text is button_text:
    font gui.interface_text_font
    size 17
    color "#9ba9ba"
    hover_color "#e4edf8"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style game_menu_navigation_frame:
    xsize 450
    yfill True

style game_menu_content_frame:
    left_margin 35
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1370

style game_menu_label:
    xpos 480
    ypos 32
    xsize 1370
    ysize 100
    background Frame("gui/memory_stone/panels/section_header.png", Borders(75, 34, 75, 34), tile=False)
    padding (38, 0)

style game_menu_label_text:
    size 30
    color "#d8e0ea"
    xalign 0.5
    yalign 0.5
    text_align 0.5
    outlines [(1, "#07101b", 0, 1)]

style ms_action_button is button:
    xsize 220
    ysize 64
    padding (14, 0)
    background Frame("gui/memory_stone/buttons/action_secondary_[prefix_]background.png", Borders(55, 30, 55, 30), tile=False)

style ms_action_button_text is button_text:
    font gui.interface_text_font
    size 21
    color "#c8d2df"
    hover_color "#f1f5fb"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style return_button is ms_action_button:
    xpos 480
    yalign 1.0
    yoffset -30

style return_button_text is ms_action_button_text

style ms_page_name_button is button:
    xsize 390
    ysize 62
    xalign 0.5
    padding (30, 0)
    background Frame("gui/memory_stone/panels/section_header.png", Borders(65, 45, 65, 45), tile=False)

style ms_page_name_input is input:
    xalign 0.5
    yalign 0.5
    text_align 0.5
    size 23
    color "#e0e7f0"
    caret "#dceaff"

style ms_slot_button is button:
    xsize 600
    ysize 180
    padding (0, 0)
    background Frame("gui/memory_stone/panels/save_slot_[prefix_]background.png", Borders(52, 26, 52, 26), tile=False)

style ms_slot_name_text is gui_text:
    size 23
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

style ms_slot_time_text is gui_text:
    size 18
    color "#aebaca"
    outlines [(1, "#07101b", 0, 1)]

style ms_slot_empty_text is gui_text:
    size 21
    color "#aebaca"
    outlines [(1, "#07101b", 0, 1)]

style ms_page_button is button:
    xsize 54
    ysize 48
    padding (4, 0)
    background Frame("gui/memory_stone/buttons/compact_[prefix_]background.png", Borders(32, 24, 32, 24), tile=False)

style ms_page_button_text is button_text:
    size 20
    color "#c2ccd8"
    hover_color "#ffffff"
    selected_color "#eff5ff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style ms_pref_slider is slider:
    xsize 560
    ysize 54
    base_bar Frame("gui/memory_stone/sliders/horizontal_[prefix_]bar.png", Borders(30, 0, 30, 0), tile=False)
    thumb "gui/memory_stone/sliders/horizontal_[prefix_]thumb.png"

style ms_pref_caption is gui_text:
    size 21
    color "#c6d0dd"
    outlines [(1, "#07101b", 0, 1)]

style ms_pref_heading is gui_text:
    size 27
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

style ms_pref_option_button is button:
    xsize 178
    ysize 62
    padding (10, 0)
    background Frame("gui/memory_stone/buttons/compact_[prefix_]background.png", Borders(32, 24, 32, 24), tile=False)

style ms_pref_option_button_text is button_text:
    size 19
    color "#c4cedb"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style check_button:
    foreground "gui/memory_stone/controls/check_[prefix_]foreground.png"
    left_padding 52
    yminimum 48

style check_button_text:
    size 21
    color "#c6d0dd"
    hover_color "#f1f5fb"

style quick_button:
    xsize 112
    ysize 48
    padding (6, 0)
    background Frame("gui/memory_stone/buttons/compact_[prefix_]background.png", Borders(30, 23, 30, 23), tile=False)

style quick_button_text:
    size 17
    color "#c1ccd9"
    hover_color "#ffffff"
    xalign 0.5
    text_align 0.5

style confirm_button:
    xsize 205
    ysize 62
    background Frame("gui/memory_stone/buttons/action_secondary_[prefix_]background.png", Borders(55, 30, 55, 30), tile=False)

style confirm_button_text:
    size 21
    color "#d3dce8"
    hover_color "#ffffff"
    xalign 0.5
    text_align 0.5

style notify_frame:
    ypos gui.notify_ypos
    background Frame("gui/memory_stone/panels/section_header.png", Borders(75, 42, 75, 42), tile=False)
    padding (34, 16)

style notify_text:
    size gui.notify_text_size
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/memory_stone/buttons/compact_idle_background.png", Borders(32, 24, 32, 24), tile=False)
    padding (26, 12)

style skip_text:
    size 20
    color "#d2dce8"

style game_menu_vscrollbar:
    xsize 26
    base_bar Frame("gui/memory_stone/sliders/vertical_[prefix_]bar.png", Borders(0, 30, 0, 30), tile=False)
    thumb "gui/memory_stone/sliders/vertical_[prefix_]thumb.png"


################################################################################
## Внутреннее меню — навигация
################################################################################

# Главная навигация остаётся стандартной. Внутри игры используется отдельная
# вертикальная панель Memory Stone.
screen navigation():

    if main_menu:

        # Главное меню оставлено по исходной схеме screens.rpy.
        vbox:
            style_prefix "navigation"
            xpos gui.navigation_xpos
            yalign 0.5
            spacing gui.navigation_spacing

            textbutton _("Начать") action Start()

            textbutton _("Загрузить") action ShowMenu("load")
            textbutton _("Настройки") action ShowMenu("preferences")

            if _in_replay:
                textbutton _("Завершить повтор") action EndReplay(confirm=True)

            textbutton _("Об игре") action ShowMenu("about")

            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                textbutton _("Помощь") action ShowMenu("help")

            if renpy.variant("pc"):
                textbutton _("Выход") action Quit(confirm=not main_menu)

    else:

        fixed:
            # Компактная пропорция панели: кнопки занимают большую часть её внутренней ширины,
            # но оставляют свободное поле вокруг декора.
            xsize 450
            yfill True

            add "gui/memory_stone/menu/pause_navigation_panel.png":
                xpos 0
                yalign 0.5
                xysize (430, 873)

            vbox:
                xalign 0.5
                xsize 385
                yalign 0.5
                spacing 4

                textbutton _("История") style "ms_navigation_button" action ShowMenu("history")
                textbutton _("Сохранить") style "ms_navigation_button" action ShowMenu("save")
                textbutton _("Загрузить") style "ms_navigation_button" action ShowMenu("load")
                textbutton _("Настройки") style "ms_navigation_button" action ShowMenu("preferences")

                if _in_replay:
                    textbutton _("Завершить повтор") style "ms_navigation_button" action EndReplay(confirm=True)
                else:
                    textbutton _("Главное меню") style "ms_navigation_button" action MainMenu()

                if renpy.variant("pc"):
                    textbutton _("Выход") style "ms_navigation_button" action Quit(confirm=True)

                hbox:
                    xalign 0.5
                    spacing 8

                    textbutton _("Об игре") style "ms_aux_navigation_button" action ShowMenu("about")

                    if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                        textbutton _("Помощь") style "ms_aux_navigation_button" action ShowMenu("help")


################################################################################
## Сохранение и загрузка — горизонтальные архивные карточки
################################################################################

screen file_slots(title):

    default page_name_value = FilePageNameInputValue(
        pattern=_("{} страница"),
        auto=_("Автосохранения"),
        quick=_("Быстрые сохранения")
    )

    use game_menu(title):

        fixed:
            xfill True
            yfill True

            button:
                style "ms_page_name_button"
                xalign 0.5
                ypos 0
                key_events True
                action page_name_value.Toggle()

                input:
                    style "ms_page_name_input"
                    value page_name_value

            grid 2 3:
                xalign 0.5
                yalign 0.49
                spacing 14

                for i in range(6):
                    $ slot = i + 1

                    button:
                        style "ms_slot_button"
                        action FileAction(slot)
                        key "save_delete" action FileDelete(slot)

                        fixed:
                            if FileLoadable(slot):
                                add Transform(FileScreenshot(slot), xysize=(166, 94)) xpos 48 ypos 48

                                vbox:
                                    xpos 222
                                    ypos 54
                                    xsize 350
                                    spacing 9

                                    text FileSaveName(slot) style "ms_slot_name_text"
                                    text FileTime(slot, format="%d.%m.%Y  ·  %H:%M", empty="") style "ms_slot_time_text"
                            else:
                                add "gui/memory_stone/icons/cross_medallion.png":
                                    xpos 88
                                    ypos 66
                                    xysize (44, 44)

                                text _("ПУСТОЙ СЛОТ") style "ms_slot_empty_text":
                                    xpos 220
                                    ypos 79

            vbox:
                xalign 0.5
                yalign 1.0
                spacing 8

                hbox:
                    xalign 0.5
                    spacing 5

                    textbutton _("<") style "ms_page_button" action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("А") style "ms_page_button" action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("Б") style "ms_page_button" action FilePage("quick")

                    for page in range(1, 10):
                        textbutton "[page]" style "ms_page_button" action FilePage(page) selected (FilePageName() == str(page))

                    textbutton _(">") style "ms_page_button" action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Загрузить Sync") style "ms_pref_option_button" action UploadSync() xalign 0.5
                    else:
                        textbutton _("Скачать Sync") style "ms_pref_option_button" action DownloadSync() xalign 0.5


################################################################################
## Настройки — текст, экран и звук
################################################################################

screen ms_pref_slider_row(icon_path, caption, pref_value):

    hbox:
        spacing 12

        add icon_path:
            xysize (44, 44)
            yalign 0.5

        vbox:
            xsize 560
            spacing 4
            text caption style "ms_pref_caption"
            bar value pref_value style "ms_pref_slider"


screen preferences():

    tag menu

    use game_menu(_("Настройки"), scroll="viewport"):

        hbox:
            spacing 28

            vbox:
                xsize 620
                spacing 22

                text _("ТЕКСТ И ЭКРАН") style "ms_pref_heading"

                hbox:
                    spacing 14
                    add "gui/memory_stone/icons/brightness_moon.png" xysize (46, 46) yalign 0.5
                    vbox:
                        spacing 8
                        text _("Режим экрана") style "ms_pref_caption"
                        hbox:
                            spacing 8
                            textbutton _("Оконный") style "ms_pref_option_button" action Preference("display", "window")
                            textbutton _("Полный экран") style "ms_pref_option_button" action Preference("display", "fullscreen")

                use ms_pref_slider_row(
                    "gui/memory_stone/icons/text_speed_quill.png",
                    _("Скорость текста"),
                    Preference("text speed")
                )

                use ms_pref_slider_row(
                    "gui/memory_stone/icons/brightness_moon.png",
                    _("Скорость автоперехода"),
                    Preference("auto-forward time")
                )

                text _("ПРОПУСК И ПЕРЕХОДЫ") style "ms_pref_heading"

                vbox:
                    style_prefix "check"
                    spacing 8
                    textbutton _("Весь текст") action Preference("skip", "toggle")
                    textbutton _("После выборов") action Preference("after choices", "toggle")
                    textbutton _("Переходов") action InvertSelected(Preference("transitions", "toggle"))

            vbox:
                xsize 620
                spacing 22

                text _("ЗВУК") style "ms_pref_heading"

                use ms_pref_slider_row(
                    "gui/memory_stone/icons/sound_speaker.png",
                    _("Общая громкость"),
                    Preference("main volume")
                )

                if config.has_music:
                    use ms_pref_slider_row(
                        "gui/memory_stone/icons/music_note.png",
                        _("Громкость музыки"),
                        Preference("music volume")
                    )

                if config.has_sound:
                    use ms_pref_slider_row(
                        "gui/memory_stone/icons/sound_speaker.png",
                        _("Громкость звуков"),
                        Preference("sound volume")
                    )

                    if config.sample_sound:
                        textbutton _("Проверить звук") style "ms_pref_option_button" action Play("sound", config.sample_sound)

                if config.has_voice:
                    use ms_pref_slider_row(
                        "gui/memory_stone/icons/sound_speaker.png",
                        _("Громкость голоса"),
                        Preference("voice volume")
                    )

                    if config.sample_voice:
                        textbutton _("Проверить голос") style "ms_pref_option_button" action Play("voice", config.sample_voice)

                vbox:
                    style_prefix "check"
                    textbutton _("Без звука") action Preference("all mute", "toggle")

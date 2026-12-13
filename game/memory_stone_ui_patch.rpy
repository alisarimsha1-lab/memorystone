
init offset = 10


style ms_navigation_button:
    xsize 340
    ysize 104
    padding (0, 0)
    xalign 0.5
    background Transform(
        "gui/memory_stone/buttons/navigation_[prefix_]background.png",
        xysize=(340, 104)
    )

style ms_main_navigation_button is ms_navigation_button:
    xsize 260
    ysize 78
    background Transform(
        "gui/memory_stone/buttons/navigation_[prefix_]background.png",
        xysize=(260, 78)
    )

style ms_main_navigation_button_text is ms_navigation_button_text:
    font "fonts/Spectral-Medium.ttf"
    size 21

style ms_navigation_button_text is button_text:
    font "fonts/Spectral-Medium.ttf"
    size 24
    color "#c2ccd8"
    hover_color "#f1f5fb"
    selected_color "#e4edf8"
    insensitive_color "#768292"
    xalign 0.5
    yalign 0.5
    text_align 0.5
    outlines [(1, "#07101b", 0, 1)]

style ms_aux_navigation_button is button:
    xsize 132
    ysize 30
    padding (3, 0)
    background None
    hover_background None

style ms_aux_navigation_button_text is button_text:
    font "fonts/Spectral-Regular.ttf"
    size 16
    color "#9ba9ba"
    hover_color "#e4edf8"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style game_menu_navigation_frame:
    xsize 380
    yfill True

style game_menu_content_frame:
    left_margin 24
    right_margin 24
    top_margin 12

style game_menu_viewport:
    xsize 1470

style game_menu_label:
    xpos 781
    ypos 24
    xsize 716
    ysize 146
    background "gui/memory_stone/panels/section_header.png"
    padding (36, 0)

style game_menu_label_text:
    font "fonts/Spectral-SemiBold.ttf"
    size 29
    color "#d8e0ea"
    xalign 0.5
    yalign 0.5
    text_align 0.5
    outlines [(1, "#07101b", 0, 1)]

style ms_action_button is button:
    xsize 226
    ysize 61
    padding (0, 0)
    background Transform(
        "gui/memory_stone/buttons/action_secondary_[prefix_]background.png",
        xysize=(226, 61)
    )

style ms_action_button_text is button_text:
    font "fonts/Spectral-Medium.ttf"
    size 20
    color "#c8d2df"
    hover_color "#f1f5fb"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style return_button is ms_action_button:
    xalign 1.0
    xoffset -60
    yalign 1.0
    yoffset -28

style return_button_text is ms_action_button_text

style return_button_wide is return_button
style return_button_wide_text is return_button_text

style return_button_text is ms_action_button_text
style ms_page_name_button is button:
    xsize 490
    ysize 100
    xalign 0.5
    padding (0, 0)
    background Transform(
        "gui/memory_stone/panels/section_header.png",
        xysize=(490, 100)
    )

style ms_page_name_input is input:
    font "fonts/Spectral-Regular.ttf"
    xalign 0.5
    yalign 0.5
    xsize 430
    text_align 0.5
    size 22
    color "#e0e7f0"
    caret "#dceaff"

style ms_slot_button is button:
    xsize 462
    ysize 119
    padding (0, 0)
    background "gui/memory_stone/panels/save_slot_[prefix_]background.png"

style ms_slot_name_text is gui_text:
    font "fonts/Spectral-Medium.ttf"
    size 22
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

style ms_slot_time_text is gui_text:
    font "fonts/Spectral-Regular.ttf"
    size 21
    color "#c5cfdd"
    outlines [(1, "#07101b", 0, 1)]
    xalign 0.5
    text_align 0.5

style ms_slot_empty_text is gui_text:
    font "fonts/Spectral-Medium.ttf"
    size 19
    color "#aebaca"
    outlines [(1, "#07101b", 0, 1)]

style ms_page_button is button:
    xsize 44
    ysize 44
    padding (0, 0)
    background None
    hover_background None

style ms_page_button_text is button_text:
    font "fonts/Spectral-Medium.ttf"
    size 20
    color "#9eacbd"
    hover_color "#ffffff"
    selected_color "#e4edf8"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style ms_pref_slider is slider:
    xsize 662
    ysize 50

    base_bar Frame(
        "gui/memory_stone/sliders/horizontal_[prefix_]bar.png",
        Borders(24, 18, 24, 18),
        tile=False
    )

    thumb Transform(
        "gui/memory_stone/sliders/horizontal_[prefix_]thumb.png",
        xysize=(40, 40)
    )

style ms_pref_caption is gui_text:
    font "fonts/Spectral-Regular.ttf"
    size 20
    color "#c6d0dd"
    outlines [(1, "#07101b", 0, 1)]

style ms_pref_heading is gui_text:
    font "fonts/Spectral-SemiBold.ttf"
    size 26
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

style ms_pref_option_button is button:
    xsize 249
    ysize 117
    padding (0, 0)
    background Transform(
        "gui/memory_stone/buttons/compact_[prefix_]background.png",
        xysize=(249, 117)
    )

style ms_pref_option_button_text is button_text:
    font "fonts/Spectral-Medium.ttf"
    size 18
    color "#c4cedb"
    hover_color "#ffffff"
    selected_color "#e0eafa"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style check_button:
    foreground Transform(
        "gui/memory_stone/controls/check_[prefix_]foreground.png",
        xysize=(56, 56)
    )
    left_padding 64
    yminimum 56

style check_button_text:
    font "fonts/Spectral-Regular.ttf"
    size 20
    color "#c6d0dd"
    hover_color "#f1f5fb"

style quick_button:
    xsize 138
    ysize 58
    padding (0, 0)
    background Transform(
        "gui/memory_stone/buttons/compact_[prefix_]background.png",
        xysize=(138, 58)
    )

style quick_button_text:
    font "fonts/Spectral-Regular.ttf"
    size 16
    color "#c1ccd9"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style confirm_button:
    xsize 226
    ysize 61
    padding (0, 0)
    background Transform(
        "gui/memory_stone/buttons/action_secondary_[prefix_]background.png",
        xysize=(226, 61)
    )

style confirm_button_text:
    font "fonts/Spectral-SemiBold.ttf"
    size 19
    color "#d3dce8"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style confirm_frame:
    xalign 0.5
    yalign 0.5
    background Frame(
        "gui/memory_stone/panels/section_header.png",
        Borders(42, 24, 42, 24),
        tile=False
    )
    padding (52, 30)

style notify_frame:
    ypos gui.notify_ypos
    background Frame(
        "gui/memory_stone/panels/section_header.png",
        Borders(42, 24, 42, 24),
        tile=False
    )
    padding (28, 12)

style notify_text:
    font "fonts/Spectral-Regular.ttf"
    size gui.notify_text_size
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

style skip_frame:
    ypos gui.skip_ypos
    background Frame(
        "gui/memory_stone/buttons/action_secondary_idle_background.png",
        Borders(48, 12, 48, 12),
        tile=False
    )
    padding (20, 8)

style skip_text:
    font "fonts/Spectral-Medium.ttf"
    size 19
    color "#d2dce8"

style game_menu_vscrollbar:
    xsize 28
    base_bar Frame(
        "gui/memory_stone/sliders/vertical_[prefix_]bar.png",
        Borders(0, 20, 0, 20),
        tile=False
    )
    # Вертикальный ползунок рассчитан на 28x30 в интерфейсе.
    thumb Transform(
        "gui/memory_stone/sliders/vertical_[prefix_]thumb.png",
        xysize=(30, 30)
    )
style say_dialogue:
    slow_cps 200
style history_text:
    font "fonts/Spectral-Regular.ttf"
    size 20
    color "#c6d0dd"
    outlines [(1, "#07101b", 0, 1)]

style history_name_text:
    font "fonts/Spectral-SemiBold.ttf"
    size 22
    color "#e0e7f0"
    outlines [(1, "#07101b", 0, 1)]

################################################################################
## Навигация: главное меню оставлено стандартным по расположению.
################################################################################

# Стандартное главное меню использует собственный префикс navigation.
style navigation_button_text is button_text:
    font "fonts/Spectral-Medium.ttf"

screen navigation():

    if main_menu:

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
            xsize 380
            yfill True

            add Transform(
                "gui/memory_stone/menu/pause_navigation_panel.png",
                xysize=(374, 788)
            ) xalign 0.5 yalign 0.5

            vbox:
                xsize 320
                xalign 0.5
                yalign 0.5
                spacing -10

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
                    spacing 5
                    textbutton _("Об игре") style "ms_aux_navigation_button" action ShowMenu("about")
                    if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                        textbutton _("Помощь") style "ms_aux_navigation_button" action ShowMenu("help")

################################################################################
## Сохранение и загрузка: динамические данные Ren'Py поверх самостоятельной карточки.
################################################################################

screen file_slots(title):

    default page_name_value = FilePageNameInputValue(
        pattern=_("{} страница"),
        auto=_("Автосохранения"),
        quick=_("Быстрые сохранения")
    )

    use game_menu(title):

        fixed:
            button:
                style "ms_page_name_button"
                xalign 0.5
                ypos 0
                key_events True
                action page_name_value.Toggle()

                input:
                    style "ms_page_name_input"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                xalign 0.5
                yalign 0.50
                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1

                    button:
                        style "ms_slot_button"
                        action FileAction(slot)
                        key "save_delete" action FileDelete(slot)

                        fixed:
                            if FileLoadable(slot):
                                add Transform(FileScreenshot(slot), xysize=(108, 65)) xpos 60 ypos 27

                                vbox:
                                    xpos 170
                                    ypos 25
                                    xsize 270
                                    spacing 8

                                    text FileSaveName(slot) style "ms_slot_name_text"

                                    text FileTime(slot, format="%d.%m.%Y  ·  %H:%M", empty="") style "ms_slot_time_text"
                            else:

                                text _("ПУСТОЙ СЛОТ") style "ms_slot_empty_text":
                                    yalign 0.5
                                    xalign 0.6

            vbox:
                xalign 0.5
                yalign 1.0
                spacing 5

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
## Настройки: две колонки помещаются в viewport 1470 px.
################################################################################

screen ms_pref_slider_row(icon_path, caption, pref_value):

    vbox:
        spacing 7

        text caption style "ms_pref_caption"

        hbox:
            spacing 8

            add icon_path:
                xysize (40, 40)
                yalign 0.5

            bar value pref_value:
                style "ms_pref_slider"
                thumb_align 0.5
                yalign 0.5


screen preferences():

    tag menu

    use game_menu(_("Настройки"), scroll="viewport"):

        hbox:
            spacing 5

            vbox:
                xsize 722
                spacing 14

                text _("ТЕКСТ И ЭКРАН") style "ms_pref_heading"

                vbox:
                    spacing 5

                    text _("Режим экрана") style "ms_pref_caption"

                    hbox:
                        spacing 5

                        add "gui/memory_stone/icons/brightness_moon.png":
                            xysize (40, 40)
                            yalign 0.5

                        textbutton _("Оконный") style "ms_pref_option_button" action Preference("display", "window") selected (not preferences.fullscreen)

                        textbutton _("Полный экран") style "ms_pref_option_button" action Preference("display", "fullscreen") selected preferences.fullscreen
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
                    spacing 3

                    text _("ПРЕДПОЧТЕНИЯ СОДЕРЖАНИЯ") style "ms_pref_heading"

                    textbutton _("18+ контент") style "ms_pref_option_button" action ShowMenu("ms_content_settings")

            vbox:
                xsize 722
                spacing 5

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
                    spacing 5
                    textbutton _("Без звука") action Preference("all mute", "toggle")

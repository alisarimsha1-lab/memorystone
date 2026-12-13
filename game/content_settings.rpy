# Настройки содержания Memorial Stone.
# Эти параметры сохраняются между запусками игры.

default persistent.ms_content_allow_profanity = True
default persistent.ms_content_show_sexual = True
default persistent.ms_content_setup_done = False

init -100 python:
    import re

    def _ms_keep_case(replacement, original):
        if original.isupper():
            return replacement.upper()
        if original[:1].isupper():
            return replacement[:1].upper() + replacement[1:]
        return replacement

    # Сначала обрабатываются устойчивые выражения, затем отдельные слова.
    _ms_censor_rules = [
        # Контекстные замены для выражений, где простая подстановка ломает грамматику.
        (r"\bв\s+каком\s+я\s+дерьме\b", "в какой передряге я оказалась"),
        (r"\bвывалила\s+дерьмо\b", "вывалила грязь"),
        (r"\bто\s+дерьмо,\s*которым\b", "та гадость, которой"),
        (r"\bхлебнуть\s+такого\s+дерьма\b", "хлебнуть столько гадостей"),
        (r"\bво\s+всем\s+этом\s+дерьме\b", "во всей этой каше"),
        (r"\bбросила\s+бы\s+все\s+это\s+дерьмо\b", "бросила бы все это к черту"),
        (r"\bвсе\s+это\s+дерьмо\b", "вся эта дрянь"),
        (r"\bот\s+этого\s+дерьма\b", "от всей этой грязи"),
        (r"\bк\s+этому\s+дерьму\b", "к этому безобразию"),
        (r"\bя\s+сейчас\s+бы\s+и\s+дерьмо\s+съела\b", "я сейчас бы и что угодно съела"),
        (r"\bпосле\s+всего\s+моего\s+дерьма\b", "после всего, что я натворила"),
        (r"\bувязла\s+в\s+собственном\s+дерьме\b", "увязла в собственной трясине"),
        (r"\bвкус\s+дерьма,\s+но\s+хотя\s+бы\s+не\s+настоящего\b", "вкус отвратительный, но хотя бы не настоящий"),
        (r"\bвкус\s+дерьма\b", "вкус дряни"),
        (r"\bсколько\s+дерьма\s+я\s+повидал\b", "сколько мерзостей я повидал"),
        (r"\bконченые\s+ублюдки\b", "проклятые мерзавцы"),
        (r"\bконченные\s+ублюдки\b", "проклятые мерзавцы"),
        (r"\bнебось,\s+обосралась\s+от\s+страха\b", "небось, перепугалась"),
        (r"\bнебось,?\s+обосралась\b", "небось перепугалась"),
        (r"\bиз\s+этого\s+сранного\s+города\b", "из этого проклятого города"),
        (r"\bв\s+этом\s+сраном\s+месте\b", "в этом паршивом месте"),
        (r"\bв\s+пизду\b", "к черту"),
        (r"\bне\s+еби\s+мне\s+мозг\b", "не морочь мне голову"),
        (r"\bсукин\s+ты\s+сын\b", "чертов ты сын"),
        (r"\bсукин\s+сын\b", "чертов сын"),
        (r"\bмерзкая\s+ты\s+сука\b", "мерзкая ты дрянь"),
        (r"\bтупая\s+ты\s+сука\b", "тупая ты дура"),
        (r"\bв\s+эту\s+суку\b", "в эту дрянь"),
        (r"\bэта\s+сука\b", "эта дрянь"),
        (r"\bрыжей\s+сучкой\b", "рыжей стервой"),
        (r"\bпоздаебало\b", "достало"),
        (r"\bзаебало\b", "достало"),
        (r"\bзаебал\b", "достал"),
        (r"\bсъебаться\b", "свалить"),
        (r"\bсъебусь\b", "свалю"),
        (r"\bнаебать\b", "обмануть"),
        (r"\bпотрахались\b", "переспали"),
        (r"\bтрахалась\b", "занималась сексом"),
        (r"\bдерьмовые\b", "паршивые"),
        (r"\bдерьмовых\b", "паршивых"),
        (r"\bдерьмовыми\b", "паршивыми"),
        (r"\bдерьмовая\b", "паршивая"),
        (r"\bдерьмовую\b", "паршивую"),
        (r"\bдерьмовое\b", "паршивое"),
        (r"\bдерьмовый\b", "паршивый"),
        (r"\bдерьмом\b", "дрянью"),
        (r"\bдерьма\b", "дряни"),
        (r"\bдерьме\b", "дряни"),
        (r"\bдерьму\b", "дряни"),
        (r"\bдерьмо\b", "дрянь"),
        (r"\bгребаные\b", "чертовы"),
        (r"\bгребаный\b", "чертов"),
        (r"\bгребаного\b", "чертового"),
        (r"\bгребанном\b", "чертовом"),
        (r"\bсранного\b", "проклятого"),
        (r"\bсранный\b", "проклятый"),
        (r"\bсраном\b", "проклятом"),
        (r"\bдолбанные\b", "проклятые"),
        (r"\bебаного\b", "чертового"),
        (r"\bебучий\b", "чертов"),
        (r"\bблядство\b", "безобразие"),
        (r"\bблядина\b", "мерзавка"),
        (r"\bблядью\b", "дрянью"),
        (r"\bбляди\b", "стервы"),
        (r"\bблядь\b", "блин"),
        (r"\bблять\b", "блин"),
        (r"\bбля\b", "блин"),
        (r"\bдолбо[ее]б\b", "идиот"),
        (r"\bдолба[ее]б\b", "идиот"),
        (r"\bуебище\b", "урод"),
        (r"\bеблан\b", "идиот"),
        (r"\bпиздец\b", "кошмар"),
        (r"\bпизду\b", "ерунду"),
        (r"\bпизда\b", "ерунда"),
        (r"\bнахуй\b", "к черту"),
        (r"\bнахера\b", "зачем"),
        (r"\bсучкой\b", "стервой"),
        (r"\bсучку\b", "стерву"),
        (r"\bсучка\b", "стерва"),
        (r"\bшлюхой\b", "проституткой"),
        (r"\bшлюхи\b", "проститутки"),
        (r"\bшлюху\b", "проститутку"),
        (r"\bшлюхе\b", "проститутке"),
        (r"\bшлюха\b", "проститутка"),
        (r"\bшлюх\b", "проституток"),
        (r"\bмудаком\b", "придурком"),
        (r"\bмудака\b", "придурка"),
        (r"\bмудаки\b", "придурки"),
        (r"\bмудак\b", "придурок"),
        (r"\bублюдками\b", "мерзавцами"),
        (r"\bублюдков\b", "мерзавцев"),
        (r"\bублюдки\b", "мерзавцы"),
        (r"\bублюдка\b", "мерзавца"),
        (r"\bублюдком\b", "мерзавцем"),
        (r"\bублюдок\b", "мерзавец"),
        (r"\bмразей\b", "мерзавцев"),
        (r"\bмрази\b", "мерзавцы"),
        (r"\bмразь\b", "мерзавец"),
        (r"\bгандон\b", "мерзавец"),
        (r"\bзалупа\b", "ерунда"),
        (r"\bжопе\b", "заднице"),
        (r"\bжопу\b", "задницу"),
        (r"\bжопа\b", "задница"),
        (r"\bсука\b", "черт"),
    ]
    _ms_censor_patterns = [
        (re.compile(pattern, re.IGNORECASE | re.UNICODE), replacement)
        for pattern, replacement in _ms_censor_rules
    ]

    def ms_replace_display_text(text):
        """Soften profanity in displayed text while preserving the original script."""
        if not isinstance(text, str):
            return text
        if getattr(persistent, "ms_content_allow_profanity", True):
            return text

        for pattern, replacement in _ms_censor_patterns:
            text = pattern.sub(
                lambda match, repl=replacement: _ms_keep_case(repl, match.group(0)),
                text
            )
        return text

    config.replace_text = ms_replace_display_text

    def ms_set_content_preference(option, value):
        fields = {
            "profanity": "ms_content_allow_profanity",
            "sexual": "ms_content_show_sexual",
        }
        field = fields.get(option)
        if field is None:
            return
        setattr(persistent, field, bool(value))
        renpy.save_persistent()
        renpy.restart_interaction()

    def ms_finish_content_setup():
        persistent.ms_content_setup_done = True
        renpy.save_persistent()


# -----------------------------------------------------------------------------
# Карточка одной настройки содержания.
# Текст кнопок не меняется при выборе: меняется только ее фон.
# -----------------------------------------------------------------------------
screen ms_content_option_card(number, heading, question, note, option,current_value, yes_caption, no_caption,card_width=650, card_height=430):

    $ choice_width = int((card_width - 100) / 2)

    frame:
        xsize card_width
        ysize card_height
        background Solid("#657b89")
        padding (1, 1)

        frame:
            xsize card_width - 2
            ysize card_height - 2
            background Solid("#0b1722f2")
            padding (28, 25)

            vbox:
                xsize card_width - 58
                ysize card_height - 52
                spacing 15

                hbox:
                    spacing 14
                    ysize 40

                    text number style "ms_content_number"

                    vbox:
                        yalign 0.5
                        text heading style "ms_content_card_heading"

                text question style "ms_content_question"

                add Solid("#657d8c") xsize 1.0 ysize 1

                text note style "ms_content_card_note"

                null height 2

                hbox:
                    xalign 0.5
                    spacing 14

                    button:
                        xsize choice_width
                        ysize 78
                        padding (10, 7)
                        background Solid("#3d596a" if current_value else "#172936")
                        hover_background Solid("#526f80" if current_value else "#2a414f")
                        action Function(ms_set_content_preference, option, True)

                        vbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 2
                            text "ДА" style "ms_content_choice_main"
                            text yes_caption style "ms_content_choice_sub"

                    button:
                        xsize choice_width
                        ysize 78
                        padding (10, 7)
                        background Solid("#3d596a" if not current_value else "#172936")
                        hover_background Solid("#526f80" if not current_value else "#2a414f")
                        action Function(ms_set_content_preference, option, False)

                        vbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 2
                            text "НЕТ" style "ms_content_choice_main"
                            text no_caption style "ms_content_choice_sub"


screen ms_content_settings_body(first_run=False):

    if first_run:
        vbox:
            xsize 1380
            xalign 0.5
            yalign 0.5
            spacing 22

            vbox:
                xsize 1380
                spacing 10

                text _("ПЕРЕД НАЧАЛОМ") style "ms_content_header"
                add Solid("#8296a3") xsize 130 ysize 2 xalign 0.5
                text _("Прежде чем приступить к истории, выберите, какие элементы содержания вы хотите видеть.") style "ms_content_intro"

            hbox:
                xalign 0.5
                spacing 24

                use ms_content_option_card(
                    "01",
                    _("ЯЗЫК ПЕРСОНАЖЕЙ"),
                    _("Сохранить оригинальную нецензурную лексику?"),
                    _("При отключении резкие выражения будут заменены более мягкими аналогами. Смысл и характер реплик сохранятся."),
                    "profanity",
                    persistent.ms_content_allow_profanity,
                    _("ОРИГИНАЛЬНАЯ РЕЧЬ"),
                    _("СМЯГЧЕННЫЕ ВЫРАЖЕНИЯ"),
                    card_width=678,
                    card_height=400
                )

                use ms_content_option_card(
                    "02",
                    _("ИНТИМНЫЕ СЦЕНЫ"),
                    _("Показывать откровенный сексуальный контент?"),
                    _("При отключении интимные эпизоды будут скрыты затемнением и не будут подробно описываться. Сюжетные последствия останутся прежними."),
                    "sexual",
                    persistent.ms_content_show_sexual,
                    _("ПОКАЗЫВАТЬ СЦЕНЫ"),
                    _("СКРЫВАТЬ СЦЕНЫ"),
                    card_width=678,
                    card_height=400
                )

            vbox:
                xalign 0.5
                spacing 8

                textbutton _("ПОДТВЕРДИТЬ И НАЧАТЬ"):
                    style "ms_content_continue_button"
                    xalign 0.5
                    action [Function(ms_finish_content_setup), Return()]

                text _("Выбранные параметры можно будет изменить позднее в настройках игры.") style "ms_content_footer_note"

    else:
        vbox:
            xsize 1470
            spacing 22

            text _("Выберите, какие элементы содержания вы хотите видеть во время игры.") style "ms_content_intro_settings"

            hbox:
                xalign 0.5
                spacing 18

                use ms_content_option_card(
                    "01",
                    _("ЯЗЫК ПЕРСОНАЖЕЙ"),
                    _("Сохранить оригинальную нецензурную лексику?"),
                    _("При отключении выражения заменяются более мягкими аналогами."),
                    "profanity",
                    persistent.ms_content_allow_profanity,
                    _("ОРИГИНАЛ"),
                    _("СМЯГЧИТЬ"),
                    card_width=535,
                    card_height=390
                )

                use ms_content_option_card(
                    "02",
                    _("ИНТИМНЫЕ СЦЕНЫ"),
                    _("Показывать откровенный сексуальный контент?"),
                    _("При отключении сцены будут скрываться затемнением."),
                    "sexual",
                    persistent.ms_content_show_sexual,
                    _("ПОКАЗЫВАТЬ"),
                    _("СКРЫВАТЬ"),
                    card_width=535,
                    card_height=390
                )

            text _("Изменения сохраняются автоматически.") style "ms_content_footer_note"


screen ms_first_content_settings():
    modal True
    zorder 200
    add gui.main_menu_background
    add Solid("#02070dc7")

    # Двойная панель создает тонкую холодную окантовку без сторонних ресурсов.
    fixed at ms_content_panel_appear:
        xalign 0.5
        yalign 0.5
        xsize 1510
        ysize 900

        add Solid("#718593") xysize (1510, 900)
        add Solid("#08131ef2") xpos 1 ypos 1 xysize (1508, 898)

        add Solid("#81939e55") xpos 62 ypos 42 xysize (1386, 1)
        add Solid("#81939e55") xpos 62 ypos 858 xysize (1386, 1)

        use ms_content_settings_body(first_run=True)

    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()


screen ms_content_settings():
    tag menu
    use game_menu(_("Настройки содержания"), scroll="viewport"):
        use ms_content_settings_body(first_run=False)


transform ms_content_panel_appear:
    alpha 0.0
    yoffset 16
    easeout 0.35 alpha 1.0 yoffset 0


style ms_content_header:
    font gui.interface_text_font
    size 47
    color "#edf1f2"
    xalign 0.5
    text_align 0.5
    outlines [(1, "#02080d88", 0, 2)]

style ms_content_intro:
    font gui.interface_text_font
    size 24
    color "#c2cdd4"
    xalign 0.5
    text_align 0.5
    xmaximum 1280

style ms_content_intro_settings:
    font gui.interface_text_font
    size 22
    color "#c2cdd4"
    xmaximum 1100

style ms_content_number:
    font gui.interface_text_font
    size 20
    color "#8fa6b5"
    yalign 0.5

style ms_content_card_heading:
    font gui.interface_text_font
    size 25
    color "#e5ebee"
    yalign 0.5
    outlines [(1, "#02080d88", 0, 1)]

style ms_content_question:
    font gui.interface_text_font
    size 23
    color "#d8e1e6"
    xmaximum 590
    line_spacing 3

style ms_content_card_note:
    font gui.interface_text_font
    size 19
    color "#aebdc6"
    xmaximum 590
    line_spacing 4

style ms_content_choice_main:
    font gui.interface_text_font
    size 23
    color "#f0f3f5"
    hover_color "#ffffff"
    xalign 0.5
    text_align 0.5

style ms_content_choice_sub:
    font gui.interface_text_font
    size 15
    color "#bfccd3"
    hover_color "#ffffff"
    xalign 0.5
    text_align 0.5

style ms_content_footer_note:
    font gui.interface_text_font
    size 17
    color "#899ba7"
    xalign 0.5
    text_align 0.5

style ms_content_continue_button:
    background Solid("#344d5d")
    hover_background Solid("#4a6678")
    xsize 570
    ysize 72
    xpadding 22
    ypadding 14

style ms_content_continue_button_text:
    font gui.interface_text_font
    size 25
    color "#ffffff"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

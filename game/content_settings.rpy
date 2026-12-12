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
        (r"\bбросила\s+бы\s+все\s+это\s+дерьмо\b", "бросила бы все это к чёрту"),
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
        (r"\bв\s+пизду\b", "к чёрту"),
        (r"\bне\s+еби\s+мне\s+мозг\b", "не морочь мне голову"),
        (r"\bсукин\s+ты\s+сын\b", "чёртов ты сын"),
        (r"\bсукин\s+сын\b", "чёртов сын"),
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
        (r"\bгребаные\b", "чёртовы"),
        (r"\bгребаный\b", "чёртов"),
        (r"\bгребаного\b", "чёртового"),
        (r"\bгребанном\b", "чёртовом"),
        (r"\bсранного\b", "проклятого"),
        (r"\bсранный\b", "проклятый"),
        (r"\bсраном\b", "проклятом"),
        (r"\bдолбанные\b", "проклятые"),
        (r"\bебаного\b", "чёртового"),
        (r"\bебучий\b", "чёртов"),
        (r"\bблядство\b", "безобразие"),
        (r"\bблядина\b", "мерзавка"),
        (r"\bблядью\b", "дрянью"),
        (r"\bбляди\b", "стервы"),
        (r"\bблядь\b", "блин"),
        (r"\bблять\b", "блин"),
        (r"\bбля\b", "блин"),
        (r"\bдолбо[её]б\b", "идиот"),
        (r"\bдолба[её]б\b", "идиот"),
        (r"\bуебище\b", "урод"),
        (r"\bеблан\b", "идиот"),
        (r"\bпиздец\b", "кошмар"),
        (r"\bпизду\b", "ерунду"),
        (r"\bпизда\b", "ерунда"),
        (r"\bнахуй\b", "к чёрту"),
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
        (r"\bсука\b", "чёрт"),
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

    def ms_finish_content_setup():
        persistent.ms_content_setup_done = True
        renpy.save_persistent()


screen ms_content_settings_body(first_run=False):
    vbox:
        xfill True
        spacing 18

        if first_run:
            text _("ПЕРЕД НАЧАЛОМ") style "ms_content_header"
            text _("Прежде чем приступить к истории, давайте определимся с некоторыми вещами. Вы можете выбрать, какие элементы содержания хотите видеть.") style "ms_content_intro"
            null height 8

        text _("1. НЕЦЕНЗУРНАЯ ЛЕКСИКА") style "ms_content_section"
        text _("Хотите ли вы оставить оригинальную речь персонажей?") style "ms_content_detail"

        hbox:
            xalign 0.5
            spacing 18
            button:
                style "ms_content_choice_button"
                xsize 500
                yminimum 68
                background (Solid("#344a55") if persistent.ms_content_allow_profanity else Solid("#182630"))
                hover_background (Solid("#4a626e") if persistent.ms_content_allow_profanity else Solid("#2b414d"))
                action Function(ms_set_content_preference, "profanity", True)
                text _("ДА — оригинальная лексика") style "ms_content_choice_button_text"
            button:
                style "ms_content_choice_button"
                xsize 500
                yminimum 68
                background (Solid("#344a55") if not persistent.ms_content_allow_profanity else Solid("#182630"))
                hover_background (Solid("#4a626e") if not persistent.ms_content_allow_profanity else Solid("#2b414d"))
                action Function(ms_set_content_preference, "profanity", False)
                text _("НЕТ — смягчить выражения") style "ms_content_choice_button_text"

        text _("При отключении нецензурные выражения заменяются более мягкими аналогами: «блин», «чёрт» и другими. Смысл реплик сохраняется.") style "ms_content_detail"

        null height 6

        text _("2. СЕКСУАЛЬНЫЙ КОНТЕНТ") style "ms_content_section"
        text _("Хотите ли вы видеть откровенные интимные сцены?") style "ms_content_detail"

        hbox:
            xalign 0.5
            spacing 18
            button:
                style "ms_content_choice_button"
                xsize 500
                yminimum 68
                background (Solid("#344a55") if persistent.ms_content_show_sexual else Solid("#182630"))
                hover_background (Solid("#4a626e") if persistent.ms_content_show_sexual else Solid("#2b414d"))
                action Function(ms_set_content_preference, "sexual", True)
                text _("ДА — показывать сцены") style "ms_content_choice_button_text"
            button:
                style "ms_content_choice_button"
                xsize 500
                yminimum 68
                background (Solid("#344a55") if not persistent.ms_content_show_sexual else Solid("#182630"))
                hover_background (Solid("#4a626e") if not persistent.ms_content_show_sexual else Solid("#2b414d"))
                action Function(ms_set_content_preference, "sexual", False)
                text _("НЕТ — скрывать сцены") style "ms_content_choice_button_text"

        text _("При отключении интимные эпизоды будут скрыты затемнением и не будут подробно описываться. Сюжетные события, отношения и их последствия останутся прежними.") style "ms_content_detail"

        if first_run:
            null height 10
            textbutton _("ПОДТВЕРДИТЬ И НАЧАТЬ"):
                style "ms_content_continue_button"
                xalign 0.5
                action [Function(ms_finish_content_setup), Return()]


screen ms_first_content_settings():
    modal True
    zorder 200
    add gui.main_menu_background
    add Solid("#03080dcc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1460
        ymaximum 930
        background Solid("#09131deF")
        padding (66, 48)

        use ms_content_settings_body(first_run=True)

    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()


screen ms_content_settings():
    tag menu
    use game_menu(_("Настройки содержания"), scroll="viewport"):
        vbox:
            xfill True
            spacing 10
            use ms_content_settings_body(first_run=False)


style ms_content_header:
    font gui.interface_text_font
    size 48
    color "#edf1f2"
    xalign 0.5
    text_align 0.5

style ms_content_intro:
    font gui.interface_text_font
    size 25
    color "#c5d0d5"
    xalign 0.5
    text_align 0.5

style ms_content_section:
    font gui.interface_text_font
    size 29
    color "#edf1f2"

style ms_content_detail:
    font gui.interface_text_font
    size 21
    color "#bdc9ce"
    xmaximum 1320

style ms_content_choice_button:
    background Solid("#182630")
    hover_background Solid("#2b414d")
    xsize 500
    yminimum 68
    xpadding 18
    ypadding 12

style ms_content_choice_button_text:
    font gui.interface_text_font
    size 22
    color "#dce4e7"
    hover_color "#ffffff"
    xalign 0.5
    text_align 0.5

style ms_content_continue_button:
    background Solid("#344a55")
    hover_background Solid("#4a626e")
    xsize 570
    yminimum 72
    xpadding 22
    ypadding 14

style ms_content_continue_button_text:
    font gui.interface_text_font
    size 26
    color "#ffffff"
    hover_color "#ffffff"
    xalign 0.5
    text_align 0.5

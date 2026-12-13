# Memorial Stone — инвентарь Лоран.
# Улики сохраняются в текущем игровом сохранении.

define ms_evidence_order = [
    "photo_cell",
    "mickey_case_fragment",
    "gladys_ambulance_form",
    "black_denim_fragment",
    "unlabelled_bottle",
    "powder_vial",
    "clonazepam_printout",
    "morgue_autopsy_report",
    "gladys_preliminary_epicrisis",
    "gladys_toxicology_report",
    "gladys_trauma_report",
    "gladys_dna_samples",
    "cameron_dossier",
    "eleanor_letters",
    "cameron_psychiatrist_note",
    "cameron_family_photo",
    "cameron_school_photo",
    "cameron_house_plans",
    "cameron_career_documents",
    "cameron_vhs_tape",
    "taenada_identity_documents",
]

define ms_evidence_catalog = {
    "photo_cell": {
        "image": "photo2",
        "title": "Фотография из изолятора",
        "kind": "ФОТОГРАФИЯ",
        "source": "Номер мотеля · моё покрывало",
        "description": "На снимке — я. Сижу в углу камеры, обхватив колени. Фотографировали изнутри изолятора. Под изображением от руки выведено: «КАЖЕТСЯ, У КОГО-ТО ПРОБЛЕМЫ =)». Я нашла фотографию на покрывале в номере уже после освобождения.",
        "note": "Кто сумел пронести фотоаппарат в камеру? Кто сделал этот снимок и как он оказался в моём номере?",
    },
    "mickey_case_fragment": {
        "image": "mikki",
        "title": "Фрагмент дела Микки Питтерсона",
        "kind": "УВИДЕННЫЙ ДОКУМЕНТ",
        "source": "Папка Кэмерона · автомобиль детектива",
        "description": "Я успела разглядеть фотографию изуродованного лица и машинописную запись: Микки Питтерсон. Дата смерти — 19.10.1996. Рид закрыл папку раньше, чем я смогла посмотреть остальные материалы.",
        "note": "Это первое подтверждение личности погибшего, из-за дела которого меня задержали. Саму папку я не забирала — только запомнила то, что успела увидеть.",
    },
    "gladys_ambulance_form": {
        "image": "ulika1",
        "title": "Вызов скорой помощи: Глэдис Хэмсон",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Аптечка в подсобке мотеля",
        "description": "Бланк датирован 20.10.1996. Пациентка — Глэдис Хэмсон. Предварительный диагноз: острое желудочно-кишечное расстройство. В записи указаны рвота и спазмы. Это произошло за два дня до того, как Глэдис нашли мёртвой.",
        "note": "Симптомы могли появиться из-за отравления ещё до обнаружения тела. Но это только запись о вызове скорой, а не заключение эксперта.",
    },
    "black_denim_fragment": {
        "image": "ulika2",
        "title": "Клочок чёрной джинсы",
        "kind": "ОБНАРУЖЕННЫЙ СЛЕД",
        "source": "Мусорные баки у мотеля",
        "description": "У мусорного бака я заметила небольшой клочок чёрной джинсовой ткани. В тот момент я его рассмотрела, но не забрала с собой.",
        "note": "Пока это просто замеченный след. Я не знаю, связан ли он с человеком в чёрной джинсовке, которого видела раньше.",
    },
    "unlabelled_bottle": {
        "image": "ulika3",
        "title": "Бутылёк без этикетки",
        "kind": "ОБЪЕКТ ОСМОТРА",
        "source": "Полка с бытовой химией · подсобка мотеля",
        "description": "Небольшой пузырёк без этикетки. Жидкость пахнет знакомо, с оттенком муската. Я перевернула его и увидела на донышке маркировку: Южная Корея.",
        "note": "Я пока не знаю, что именно было внутри. Бутылёк я осмотрела на месте — в тот момент я не забирала его с собой.",
    },
    "powder_vial": {
        "image": "ulika4",
        "title": "Пузырёк с белым порошком",
        "kind": "ФИЗИЧЕСКАЯ УЛИКА",
        "source": "Мусорное ведро в подсобке мотеля",
        "description": "Я нашла маленький стеклянный пузырёк со стёртой этикеткой среди мелкого мусора под столом. На дне осталось немного белого порошка.",
        "note": "Я связываю эту находку с возможным отравлением Глэдис, но не знаю, что это за порошок. Его состав ещё нужно установить.",
    },
    "clonazepam_printout": {
        "thumb": "document",
        "title": "Распечатка о клоназепаме и алкоголе",
        "kind": "РАСПЕЧАТКА ИЗ ИНТЕРНЕТА",
        "source": "Мусорное ведро в подсобке мотеля",
        "description": "Рядом с пузырьком я нашла скомканный листок. В распечатке утверждается, что сочетание клоназепама с алкоголем может вызывать тяжёлые желудочно-кишечные расстройства, рвоту и спутанность сознания.",
        "note": "Это всего лишь распечатка из интернета, а не медицинское или токсикологическое заключение. Информацию ещё нужно проверить.",
    },
    "morgue_autopsy_report": {
        "image": "morg3",
        "thumb": "document",
        "title": "Заключение патологоанатома",
        "kind": "СУДЕБНО-МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Папка с материалами вскрытия · морг Мемори Стоун",
        "description": "В официальном заключении ножевое ранение указано как причина смерти Глэдис Хэмсон. Я пролистала папку с материалами вскрытия, пытаясь найти что-нибудь, что объяснило бы её состояние до смерти.",
        "note": "Одно ножевое ранение не объясняет симптомы отравления и остальные повреждения, о которых говорится в приложениях к делу.",
    },
    "gladys_preliminary_epicrisis": {
        "image": "morg3",
        "thumb": "medical",
        "title": "Предварительный эпикриз Глэдис",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Папка с материалами вскрытия · морг",
        "description": "В записи о поступлении указаны симптомы острого отравления — рвота и спутанность сознания, — а также ушибленно-рваная рана на затылке. Я складываю факты в одну последовательность: сначала отравление, затем удар по голове и ножевое ранение.",
        "note": "Это моя версия, составленная по прочитанному документу. Последовательность событий пока не подтверждена окончательно.",
    },
    "gladys_toxicology_report": {
        "image": "morg3",
        "thumb": "document",
        "title": "Токсикологическое заключение",
        "kind": "РЕЗУЛЬТАТЫ АНАЛИЗОВ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Я нахожу в приложениях результаты токсикологии. Там указаны следы отравления и сложное химическое название вещества, которое мне ничего не говорит.",
        "note": "Факт отравления подтверждается материалами токсикологии, но конкретное вещество я пока не могу определить.",
    },
    "gladys_trauma_report": {
        "image": "morg3",
        "thumb": "medical",
        "title": "Описание телесных повреждений",
        "kind": "СУДЕБНО-МЕДИЦИНСКОЕ ЗАКЛЮЧЕНИЕ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "На лице и предплечьях Глэдис я замечаю синяки. В документе также описаны множественные оскольчатые переломы рёбер. Судя по заключению, для таких повреждений потребовалась большая сила.",
        "note": "Эти травмы не похожи на последствия обычной рукопашной схватки с человеком комплекции Глэдис. Кто мог причинить ей такой вред?",
    },
    "gladys_dna_samples": {
        "image": "morg3",
        "thumb": "identity",
        "title": "Следы под ногтями Глэдис",
        "kind": "БИОЛОГИЧЕСКИЕ ОБРАЗЦЫ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Я читаю, что под ногтями Глэдис обнаружили клетки чужеродного эпителия и кровь. Образцы собрали и отправили на ДНК-экспертизу.",
        "note": "Похоже, Глэдис могла сопротивляться нападавшему. Но результатов ДНК-экспертизы в найденных мной материалах пока нет.",
    },
    "cameron_dossier": {
        "thumb": "folder",
        "title": "Досье на меня",
        "kind": "ЛИЧНОЕ ДЕЛО",
        "source": "Нижний ящик рабочего стола Кэмерона",
        "description": "В нижнем ящике рабочего стола Рида я нахожу досье на себя. Внутри — сухие факты, которые можно было собрать за короткое время. Он явно занимался мной не только в рамках официального дела.",
        "note": "Почему он хранит мои материалы дома, а не в участке? Не доверяет коллегам или хочет держать меня под личным наблюдением?",
    },
    "eleanor_letters": {
        "thumb": "letters",
        "title": "Письма Элеоноры Рид",
        "kind": "ЛИЧНАЯ ПЕРЕПИСКА",
        "source": "Рабочий стол Кэмерона · дом детектива",
        "description": "Я нахожу два письма с гербом Сиэтла. Оба подписаны Элеонорой Рид. Она обращается к Кэмерону как к «Кэми», просит позвонить и пишет, что ей одиноко без семьи.",
        "note": "Значит, в Сиэтле у него остался человек, который ждёт его возвращения. Интересно, почему он так долго не отвечает?",
    },
    "cameron_psychiatrist_note": {
        "thumb": "medical",
        "title": "Справка частного психиатра",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Аптечка в доме Кэмерона",
        "description": "Под упаковкой препарата «Ситалопрам» я нахожу справку частного психиатра из Сиэтла. В ней есть рекомендация избегать триггерных сред.",
        "note": "Я начинаю делать выводы о состоянии Кэмерона, но сама справка не раскрывает диагноз. Одной этой бумаги недостаточно, чтобы понять, что с ним происходит.",
    },
    "cameron_family_photo": {
        "thumb": "photo",
        "title": "Семейная фотография Ридов",
        "kind": "ФОТОГРАФИЯ",
        "source": "Коробка в гардеробной Кэмерона",
        "description": "На снимке — строгий мужчина, женщина и трое детей. Кэмерону около двенадцати. Я переворачиваю фотографию и вижу дату: 20.07.1978.",
        "note": "У него была семья и собственная жизнь в Мемори Стоун задолго до нынешнего расследования. Этот город связан с ним гораздо глубже, чем я думала.",
    },
    "cameron_school_photo": {
        "thumb": "photo",
        "title": "Фотография школьной команды",
        "kind": "ФОТОГРАФИЯ",
        "source": "Коробка в гардеробной Кэмерона",
        "description": "Я нахожу фотографию школьной команды: футболисты в одинаковой форме, рядом чирлидерши. На растяжке за их спинами написано: «Школа Мемори Стоун».",
        "note": "Теперь я знаю, что Кэмерон вырос здесь. Его связь с городом гораздо глубже, чем временное назначение детектива.",
    },
    "cameron_house_plans": {
        "thumb": "blueprint",
        "title": "Чертежи дома с пометками",
        "kind": "ЛИЧНЫЕ ЗАПИСИ",
        "source": "Запертый ящик в гардеробной Кэмерона",
        "description": "Я вскрываю скрепкой запертый ящик и нахожу архитектурные планы дома. Это не оригиналы, а собственные чертежи Рида. Красной пастой он исписал их словами: «Снести стену, перегородку, крыльцо», «Избавиться», «Сжечь».",
        "note": "Похоже, он мысленно разрушал этот дом — место, которое воспринимает как тюрьму. Но так и не смог уйти от него.",
    },
    "cameron_career_documents": {
        "thumb": "folder",
        "title": "Документы из полицейской академии",
        "kind": "СЛУЖЕБНЫЕ ДОКУМЕНТЫ",
        "source": "Коробка в нижнем ящике гардеробной",
        "description": "Рядом с бейсболкой полицейской академии я нахожу приказ о назначении Кэмерона старшим детективом, распечатку новости о его провале и приказ о временном переводе в Мемори Стоун.",
        "note": "Теперь мне понятнее, почему он оказался здесь. Судя по документам, перевод стал для него болезненным ударом по карьере.",
    },
    "cameron_vhs_tape": {
        "thumb": "vhs",
        "title": "Видеокассета «МЫ. 1990»",
        "kind": "ВИДЕОЗАПИСЬ",
        "source": "Коробка с VHS-кассетами в доме Кэмерона",
        "description": "На самодельной наклейке одной из кассет размашистым почерком выведено: «МЫ. 1990». Я нахожу её среди других записей. Пока я не знаю, что именно записано на плёнке.",
        "note": "Что скрывается на этой записи? И почему на кассете написано именно «МЫ»?",
    },
    "taenada_identity_documents": {
        "thumb": "identity",
        "title": "Документы с лицом Таэнады",
        "kind": "МАТЕРИАЛЫ ДЕЛА ПИТТЕРСОНА",
        "source": "Папка Микки Питтерсона · полицейский участок",
        "description": "В папке я нахожу фотографии мест преступлений, посмертные снимки и копии удостоверений на разные имена. Под именами Стив Миллер, Хан Исыль и другими я узнаю одно и то же лицо — Чоэсо Таэнада.",
        "note": "Это одно из самых тревожных открытий. Почему лицо Таэнады появляется в материалах, связанных с несколькими чужими личностями? И что именно я сейчас увидела?",
    },
}


define ms_evidence_icon_map = {
    "photo_cell": "photo_cell",
    "mickey_case_fragment": "case_folder",
    "gladys_ambulance_form": "ambulance_form",
    "black_denim_fragment": "denim_fragment",
    "unlabelled_bottle": "empty_bottle",
    "powder_vial": "powder_vial",
    "clonazepam_printout": "printed_note",
    "morgue_autopsy_report": "body_chart",
    "gladys_preliminary_epicrisis": "medical_form",
    "gladys_toxicology_report": "medical_report",
    "gladys_trauma_report": "doctor_note",
    "gladys_dna_samples": "dna_sample",
    "cameron_dossier": "dossier",
    "eleanor_letters": "letters",
    "cameron_psychiatrist_note": "medical_form",
    "cameron_family_photo": "family_photo",
    "cameron_school_photo": "school_photo",
    "cameron_house_plans": "blueprints",
    "cameron_career_documents": "police_credentials",
    "cameron_vhs_tape": "vhs_tape",
    "taenada_identity_documents": "identity_documents",
}

default ms_evidence_found = []

init python:
    def ms_add_evidence(evidence_id, notify=True):
        """Добавляет найденную улику один раз в текущее сохранение."""
        catalog = store.ms_evidence_catalog
        found = store.ms_evidence_found

        if evidence_id not in catalog:
            renpy.log("Unknown Memorial Stone evidence id: {}".format(evidence_id))
            return

        if evidence_id not in found:
            found.append(evidence_id)

            if notify:
                title = catalog[evidence_id]["title"]
                renpy.notify("Новая улика: {}".format(title))

    def ms_evidence_icon_path(evidence_id):
        icon_name = store.ms_evidence_icon_map.get(evidence_id, "document")
        return "gui/memory_stone/inventory/items/{}.png".format(icon_name)

    def ms_evidence_preview(evidence_id, large=False):
        """Иконка в сетке; в карточке — оригинальная сцена, если она задана."""
        item = store.ms_evidence_catalog[evidence_id]
        if large and item.get("image"):
            return Transform(item["image"], xysize=(610, 344))

        image = ms_evidence_icon_path(evidence_id)
        size = (320, 320) if large else (150, 150)
        return Transform(image, xysize=size)

    def ms_evidence_page_ids(page, page_size=15):
        found = [eid for eid in store.ms_evidence_order if eid in store.ms_evidence_found]
        start = page * page_size
        return found[start:start + page_size]

init 20 python:
    if "ms_inventory_launcher" not in config.overlay_screens:
        config.overlay_screens.append("ms_inventory_launcher")


# Рюкзак расположен в свободной левой части рамки диалога.
screen ms_inventory_launcher():
    zorder 120

    if not main_menu and renpy.get_screen("game_menu") is None and renpy.get_screen("ms_evidence_inventory") is None:
        key "K_i" action Show("ms_evidence_inventory")

        button:
            xpos 112
            ypos 850
            xsize 150
            ysize 150
            padding (0, 0)
            background None
            hover_background None
            action Show("ms_evidence_inventory")
            tooltip "Открыть рюкзак · улик: [len(ms_evidence_found)]"

            add Transform("gui/memory_stone/icons/backpack_inventory.png", xysize=(150, 150))

        if ms_evidence_found:
            fixed:
                xpos 229
                ypos 846
                xsize 44
                ysize 44
                add Transform("gui/memory_stone/decor/round_cross_seal.png", xysize=(44, 44))
                text "[len(ms_evidence_found)]":
                    font gui.interface_text_font
                    size 14
                    color "#f2f4f6"
                    xalign 0.5
                    yalign 0.5


screen ms_evidence_inventory():
    modal True
    zorder 220
    default inventory_page = 0

    $ total_found = len(ms_evidence_found)
    $ total_pages = max(1, (total_found + 14) // 15)
    if inventory_page >= total_pages:
        $ inventory_page = total_pages - 1
    $ page_items = ms_evidence_page_ids(inventory_page, 15)

    add Solid("#02050bdc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1740
        ysize 970
        background Frame("gui/memory_stone/inventory/inventory_panel.png", Borders(70, 70, 70, 70), tile=False)
        padding (38, 30)

        hbox:
            xsize 1664
            ysize 910
            spacing 26

            # Левая секция — визуальная часть рюкзака и общий прогресс.
            frame:
                xsize 250
                ysize 910
                padding (13, 18)
                background Solid("#09131ddd")

                vbox:
                    xsize 224
                    ysize 874
                    spacing 15

                    text "ЛИЧНЫЕ НАХОДКИ" style "ms_inventory_sidebar_heading" xalign 0.5 text_align 0.5
                    add Transform("gui/memory_stone/icons/backpack_inventory.png", xysize=(205, 205)) xalign 0.5
                    add Solid("#667d8d") xsize 190 ysize 1 xalign 0.5

                    text "СОБРАНО" style "ms_inventory_count_label" xalign 0.5
                    text "[total_found] / [len(ms_evidence_order)]" style "ms_inventory_count" xalign 0.5

                    frame:
                        xsize 220
                        ysize 8
                        padding (0, 0)
                        background Solid("#263847")
                        if total_found:
                            frame:
                                xsize int(220 * total_found / len(ms_evidence_order))
                                ysize 8
                                padding (0, 0)
                                background Solid("#9baec0")

                    text "Документы, фотографии и предметы, которые удалось обнаружить во время расследования." style "ms_inventory_sidebar_note"

                    null height 1
                    add Transform("gui/memory_stone/decor/butterfly_specimen.png", xysize=(94, 94)) xalign 0.5
                    text "MEMORY STONE" style "ms_inventory_sidebar_stamp" xalign 0.5

            # Правая секция — сетка найденных предметов.
            vbox:
                xsize 1388
                ysize 910
                spacing 14

                fixed:
                    xsize 1388
                    ysize 70
                    vbox:
                        xpos 0
                        ypos 0
                        spacing 3
                        text "АРХИВ УЛИК" style "ms_inventory_heading"
                        text "Каждая находка хранит свою историю." style "ms_inventory_subheading"
                    textbutton "×" style "ms_inventory_close_x" action Hide("ms_evidence_inventory") xpos 1340 ypos 0

                add Solid("#708697") xsize 1388 ysize 1

                grid 5 3:
                    xsize 1298
                    ysize 702
                    xalign 0.0
                    spacing 12

                    for slot_index in range(15):
                        if slot_index < len(page_items):
                            $ evidence_id = page_items[slot_index]
                            button:
                                style "ms_inventory_slot_button"
                                action Show("ms_evidence_detail", evidence_id=evidence_id)
                                tooltip ms_evidence_catalog[evidence_id]["title"]

                                vbox:
                                    xsize 230
                                    ysize 214
                                    spacing 4

                                    add ms_evidence_preview(evidence_id):
                                        xalign 0.5
                                        yalign 0.5

                                    text ms_evidence_catalog[evidence_id]["title"] style "ms_inventory_slot_title" xalign 0.5 text_align 0.5
                                    text ms_evidence_catalog[evidence_id]["kind"] style "ms_inventory_slot_kind" xalign 0.5 text_align 0.5
                        else:
                            frame:
                                style "ms_inventory_empty_slot"
                                null

                fixed:
                    xsize 1388
                    ysize 46

                    text "НАЙДЕНО: [total_found]" style "ms_inventory_footer" xpos 0 yalign 0.5
                    hbox:
                        xpos 850
                        ypos 0
                        spacing 12
                        textbutton "‹" style "ms_inventory_page_button" action SetScreenVariable("inventory_page", max(0, inventory_page - 1)) sensitive (inventory_page > 0)
                        text "СТРАНИЦА [inventory_page + 1] / [total_pages]" style "ms_inventory_page_label" yalign 0.5
                        textbutton "›" style "ms_inventory_page_button" action SetScreenVariable("inventory_page", min(total_pages - 1, inventory_page + 1)) sensitive (inventory_page < total_pages - 1)

    key "K_ESCAPE" action Hide("ms_evidence_inventory")
    key "K_i" action Hide("ms_evidence_inventory")


screen ms_evidence_detail(evidence_id):
    modal True
    zorder 230

    add Solid("#02060be8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1580
        ysize 900
        background Frame("gui/memory_stone/inventory/detail_panel.png", Borders(70, 70, 70, 70), tile=False)
        padding (42, 34)

        vbox:
            xsize 1496
            ysize 832
            spacing 17

            fixed:
                xsize 1496
                ysize 72
                vbox:
                    xpos 0
                    ypos 0
                    spacing 4
                    text ms_evidence_catalog[evidence_id]["kind"] style "ms_inventory_detail_kind"
                    text ms_evidence_catalog[evidence_id]["title"] style "ms_inventory_detail_title"
                textbutton "×" style "ms_inventory_close_x" action Hide("ms_evidence_detail") xpos 1448 ypos 0

            add Solid("#708697") xsize 1496 ysize 1

            hbox:
                xsize 1496
                ysize 660
                spacing 30

                vbox:
                    xsize 610
                    spacing 12

                    frame:
                        xsize 610
                        ysize 344
                        padding (7, 7)
                        background Solid("#080f18")
                        add ms_evidence_preview(evidence_id, large=True):
                            xalign 0.5
                            yalign 0.5

                    text "ГДЕ Я ЭТО НАШЛА" style "ms_inventory_label"
                    text ms_evidence_catalog[evidence_id]["source"] style "ms_inventory_source"

                viewport:
                    xsize 856
                    ysize 660
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    vbox:
                        xsize 856
                        spacing 13

                        text "ЧТО Я ЗАПОМНИЛА" style "ms_inventory_label"
                        text ms_evidence_catalog[evidence_id]["description"] style "ms_inventory_detail_body"

                        null height 8
                        add Solid("#657d8c") xsize 856 ysize 1
                        text "МОИ МЫСЛИ" style "ms_inventory_label"
                        text ms_evidence_catalog[evidence_id]["note"] style "ms_inventory_detail_note"

            hbox:
                xsize 1496
                textbutton "НАЗАД К ЯЧЕЙКАМ" style "ms_inventory_close_button" action Hide("ms_evidence_detail") xalign 1.0

    key "K_ESCAPE" action Hide("ms_evidence_detail")


# ---------- Inventory styles ----------
style ms_inventory_sidebar_heading is gui_text:
    font gui.interface_text_font
    size 19
    color "#c2cfda"
    outlines [(1, "#07101b", 0, 1)]

style ms_inventory_sidebar_note is gui_text:
    font gui.interface_text_font
    size 16
    color "#9eafbc"
    xmaximum 210
    xalign 0.5
    text_align 0.5
    line_spacing 4

style ms_inventory_sidebar_stamp is gui_text:
    font "fonts/Spectral-Medium.ttf"
    size 13
    color "#8195a5"
    outlines [(1, "#07101b", 0, 1)]

style ms_inventory_heading is gui_text:
    font gui.interface_text_font
    size 36
    color "#e4ebee"
    outlines [(1, "#07101b", 0, 1)]

style ms_inventory_subheading is gui_text:
    font gui.interface_text_font
    size 18
    color "#aebdc7"

style ms_inventory_count_label is gui_text:
    font gui.interface_text_font
    size 14
    color "#8fa6b6"

style ms_inventory_count is gui_text:
    font gui.interface_text_font
    size 29
    color "#e0e8ed"

style ms_inventory_slot_button is button:
    xsize 250
    ysize 226
    padding (10, 6)
    background "gui/memory_stone/inventory/slot_idle.png"
    hover_background "gui/memory_stone/inventory/slot_hover.png"
    selected_background "gui/memory_stone/inventory/slot_selected.png"

style ms_inventory_empty_slot is frame:
    xsize 250
    ysize 226
    padding (0, 0)
    background "gui/memory_stone/inventory/slot_empty.png"

style ms_inventory_slot_title is gui_text:
    font gui.interface_text_font
    size 16
    color "#e1e8ec"
    xmaximum 226
    outlines [(1, "#07101b", 0, 1)]

style ms_inventory_slot_kind is gui_text:
    font gui.interface_text_font
    size 10
    color "#94a7b3"
    xmaximum 226

style ms_inventory_footer is gui_text:
    font gui.interface_text_font
    size 14
    color "#9aabba"

style ms_inventory_page_label is gui_text:
    font gui.interface_text_font
    size 15
    color "#b8c6ce"

style ms_inventory_page_button is button:
    xsize 48
    ysize 42
    padding (0, 0)
    background "gui/memory_stone/inventory/page_idle.png"
    hover_background "gui/memory_stone/inventory/page_hover.png"

style ms_inventory_page_button_text is button_text:
    font gui.interface_text_font
    size 28
    color "#cbd7dd"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style ms_inventory_close_button is button:
    xsize 190
    ysize 48
    padding (12, 0)
    background "gui/memory_stone/buttons/action_secondary_[prefix_]background.png"

style ms_inventory_close_button_text is button_text:
    font gui.interface_text_font
    size 16
    color "#cbd7dd"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style ms_inventory_close_x is button:
    xsize 48
    ysize 48
    padding (0, 0)
    background "gui/memory_stone/inventory/page_idle.png"
    hover_background "gui/memory_stone/inventory/page_hover.png"

style ms_inventory_close_x_text is button_text:
    font gui.interface_text_font
    size 27
    color "#cbd7dd"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    text_align 0.5

style ms_inventory_detail_kind is gui_text:
    font gui.interface_text_font
    size 16
    color "#91a7b5"

style ms_inventory_detail_title is gui_text:
    font gui.interface_text_font
    size 32
    color "#e6edf0"
    outlines [(1, "#07101b", 0, 1)]

style ms_inventory_label is gui_text:
    font gui.interface_text_font
    size 16
    color "#8fa8b7"

style ms_inventory_source is gui_text:
    font gui.interface_text_font
    size 18
    color "#c5d0d6"
    xmaximum 590
    line_spacing 4

style ms_inventory_detail_body is gui_text:
    font gui.interface_text_font
    size 22
    color "#d2dce2"
    xmaximum 760
    line_spacing 6

style ms_inventory_detail_note is gui_text:
    font gui.interface_text_font
    size 20
    color "#d7c8a9"
    xmaximum 760
    line_spacing 6

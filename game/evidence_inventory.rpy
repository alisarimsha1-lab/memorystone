# Memorial Stone — архив улик.
# Все записи сохраняются внутри текущего сохранения и открываются по мере обнаружения.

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
        "source": "Номер мотеля · комната Лоран",
        "description": "На снимке Лоран, сжавшаяся в углу камеры и обхватившая колени. Фотография сделана изнутри изолятора. Под изображением от руки написано: «КАЖЕТСЯ, У КОГО-ТО ПРОБЛЕМЫ =)». Снимок оказался на покрывале в номере после освобождения Лоран.",
        "note": "Кто пронёс фотоаппарат в камеру? Кто сделал снимок и каким образом он оказался в номере?"
    },
    "mickey_case_fragment": {
        "image": "mikki",
        "title": "Фрагмент дела Микки Питтерсона",
        "kind": "УВИДЕННЫЙ ДОКУМЕНТ",
        "source": "Папка Кэмерона Рида · автомобиль детектива",
        "description": "Лоран успела увидеть фотографию изуродованного лица и машинописную запись: Микки Питтерсон. Дата смерти — 19.10.1996. Саму папку Рид закрыл прежде, чем Лоран смогла рассмотреть остальные материалы.",
        "note": "Это первое подтверждение личности погибшего, чьё дело связано с задержанием Лоран. Документ она не забрала — в архив внесено то, что ей удалось запомнить."
    },
    "gladys_ambulance_form": {
        "image": "ulika1",
        "title": "Вызов скорой помощи: Глэдис Хэмсон",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Аптечка в подсобке мотеля",
        "description": "Бланк датирован 20.10.1996. Пациентка — Глэдис Хэмсон. Предварительный диагноз: острое желудочно-кишечное расстройство. Указаны рвота и спазмы. Обращение произошло за два дня до того, как Глэдис нашли мёртвой.",
        "note": "Симптомы могли быть связаны с отравлением ещё до обнаружения тела. Это не заключение эксперта, а предварительная запись о вызове скорой."
    },
    "black_denim_fragment": {
        "image": "ulika2",
        "title": "Клочок чёрной джинсы",
        "kind": "ОБНАРУЖЕННЫЙ СЛЕД",
        "source": "Мусорные баки у мотеля",
        "description": "У мусорного бака Лоран замечает небольшой клочок чёрной джинсовой ткани. В найденной сцене она рассматривает фрагмент, но не говорит, что забирает его с собой.",
        "note": "Пока это только замеченный след. Его связь с неизвестным человеком в чёрной джинсовке не установлена."
    },
    "unlabelled_bottle": {
        "image": "ulika3",
        "title": "Бутылёк без этикетки",
        "kind": "ОБЪЕКТ ОСМОТРА",
        "source": "Полка с бытовой химией в подсобке",
        "description": "Небольшой пузырёк без этикетки. Жидкость пахнет знакомо, с оттенком муската. На донышке Лоран замечает маркировку страны изготовления — Южная Корея.",
        "note": "Состав жидкости пока неизвестен. Лоран осматривает бутылёк на месте; в тексте не указано, что она его забирает."
    },
    "powder_vial": {
        "image": "ulika4",
        "title": "Пузырёк с белым порошком",
        "kind": "ФИЗИЧЕСКАЯ УЛИКА",
        "source": "Мусорное ведро в подсобке мотеля",
        "description": "Маленький стеклянный пузырёк со стёртой этикеткой. На дне осталось немного белого порошка. Он найден среди мелкого мусора под столом.",
        "note": "Лоран связывает находку с возможным отравлением Глэдис, но состав порошка не установлен."
    },
    "clonazepam_printout": {
        "image": "ulika4",
        "title": "Распечатка о клоназепаме и алкоголе",
        "kind": "РАСПЕЧАТКА ИЗ ИНТЕРНЕТА",
        "source": "Мусорное ведро в подсобке мотеля",
        "description": "Скомканный листок утверждает, что сочетание клоназепама с алкоголем может вызывать тяжёлые желудочно-кишечные расстройства, рвоту и спутанность сознания.",
        "note": "Это распечатка из интернета, а не медицинское или токсикологическое заключение. Информация требует проверки."
    },
    "morgue_autopsy_report": {
        "image": "morg3",
        "title": "Заключение патологоанатома",
        "kind": "СУДЕБНО-МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Морг Мемори Стоун",
        "description": "В официальном заключении указано ножевое ранение как причина смерти Глэдис Хэмсон. Лоран просматривает папку с материалами вскрытия.",
        "note": "Само по себе ножевое ранение не объясняет предыдущие симптомы и другие обнаруженные повреждения."
    },
    "gladys_preliminary_epicrisis": {
        "image": "morg3",
        "title": "Предварительный эпикриз Глэдис",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Папка с материалами вскрытия · морг",
        "description": "В записи о поступлении указаны симптомы острого отравления — рвота и спутанность сознания, — а также ушибленно-рваная рана на затылке. Лоран предполагает последовательность: сначала отравление, затем удар по голове и ножевое ранение.",
        "note": "Это версия Лоран, составленная по прочитанному документу. Последовательность событий ещё требует подтверждения."
    },
    "gladys_toxicology_report": {
        "image": "morg3",
        "title": "Токсикологическое заключение",
        "kind": "РЕЗУЛЬТАТЫ АНАЛИЗОВ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "В приложениях к заключению указаны следы отравления. Лоран видит сложное химическое название вещества, но не может его распознать.",
        "note": "Факт отравления подтверждается материалами токсикологии, однако конкретное вещество Лоран пока не идентифицировала."
    },
    "gladys_trauma_report": {
        "image": "morg3",
        "title": "Описание телесных повреждений",
        "kind": "СУДЕБНО-МЕДИЦИНСКОЕ ЗАКЛЮЧЕНИЕ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "На теле Глэдис заметны синяки на скуле и предплечье. В документе также описаны множественные оскольчатые переломы рёбер, характер которых указывает на воздействие большой силы.",
        "note": "Повреждения не похожи на последствия обычной рукопашной схватки с человеком комплекции Глэдис."
    },
    "gladys_dna_samples": {
        "image": "morg3",
        "title": "Следы под ногтями Глэдис",
        "kind": "БИОЛОГИЧЕСКИЕ ОБРАЗЦЫ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Под ногтями жертвы обнаружены клетки чужеродного эпителия и кровь. В документе указано, что образцы собраны и направлены на ДНК-экспертизу.",
        "note": "Возможно, Глэдис сопротивлялась нападавшему. Результатов ДНК-экспертизы в найденном фрагменте нет."
    },
    "cameron_dossier": {
        "title": "Досье на Лоран",
        "kind": "ЛИЧНОЕ ДЕЛО",
        "source": "Рабочий стол Кэмерона · дом детектива",
        "description": "В нижнем ящике рабочего стола лежит досье на Лоран. Внутри — сухие факты о ней, которые можно было собрать за короткое время.",
        "note": "Почему Рид хранит материалы о Лоран дома, а не в участке? Он не доверяет коллегам или хочет держать её под личным наблюдением?"
    },
    "eleanor_letters": {
        "title": "Письма Элеоноры Рид",
        "kind": "ЛИЧНАЯ ПЕРЕПИСКА",
        "source": "Рабочий стол Кэмерона · дом детектива",
        "description": "Два письма с гербом Сиэтла подписаны Элеонорой Рид. Она обращается к Кэмерону как к «Кэми», просит позвонить и пишет, что ей одиноко без семьи.",
        "note": "Письма показывают, что у Кэмерона осталась близкая связь с Сиэтлом и человеком, который ждёт его возвращения."
    },
    "cameron_psychiatrist_note": {
        "title": "Справка частного психиатра",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Аптечка в доме Кэмерона",
        "description": "Под упаковкой препарата «Ситалопрам» лежит справка частного психиатра из Сиэтла с рекомендацией избегать триггерных сред.",
        "note": "Лоран делает выводы о состоянии Кэмерона, но сама справка не раскрывает диагноз и не даёт оснований трактовать его однозначно."
    },
    "cameron_family_photo": {
        "title": "Семейная фотография Ридов",
        "kind": "ФОТОГРАФИЯ",
        "source": "Коробка в гардеробной Кэмерона",
        "description": "На снимке строгий мужчина, женщина и трое детей. Кэмерону около двенадцати лет. На обороте стоит дата 20.07.1978.",
        "note": "Фотография подтверждает, что у Кэмерона была семья и собственная жизнь в Мемори Стоун задолго до нынешнего расследования."
    },
    "cameron_school_photo": {
        "title": "Фотография школьной команды",
        "kind": "ФОТОГРАФИЯ",
        "source": "Коробка в гардеробной Кэмерона",
        "description": "На снимке футбольная команда средней школы и чирлидерши. На растяжке за их спинами написано: «Школа Мемори Стоун».",
        "note": "Кэмерон вырос в этом городе. Его связь с Мемори Стоун гораздо глубже, чем временное назначение детектива."
    },
    "cameron_house_plans": {
        "title": "Чертежи дома с пометками",
        "kind": "ЛИЧНЫЕ ЗАПИСИ",
        "source": "Запертый ящик в гардеробной Кэмерона",
        "description": "Архитектурные планы дома испещрены красными пометками: «Снести стену, перегородку, крыльцо», «Избавиться», «Сжечь».",
        "note": "Похоже, Кэмерон мысленно пытался разрушить дом, который воспринимает как тюрьму."
    },
    "cameron_career_documents": {
        "title": "Документы из полицейской академии",
        "kind": "СЛУЖЕБНЫЕ ДОКУМЕНТЫ",
        "source": "Коробка в нижнем ящике гардеробной",
        "description": "Рядом с бейсболкой полицейской академии лежат приказ о назначении Кэмерона старшим детективом, распечатка новости о его провале и приказ о временном переводе в Мемори Стоун.",
        "note": "Документы объясняют, почему Кэмерон оказался в городе, который, судя по его вещам, связан с болезненными воспоминаниями."
    },
    "cameron_vhs_tape": {
        "title": "Видеокассета «МЫ. 1990»",
        "kind": "ВИДЕОЗАПИСЬ",
        "source": "Коробка с VHS-кассетами в доме Кэмерона",
        "description": "На самодельной наклейке одной из кассет размашистым почерком выведено: «МЫ. 1990». На записи Лоран видит Кэмерона рядом с неизвестной девушкой — он смеётся и выглядит совсем иначе, чем сейчас.",
        "note": "Запись открывает часть прошлого Кэмерона, которую он не показывает окружающим."
    },
    "taenada_identity_documents": {
        "title": "Документы с лицом Таэнады",
        "kind": "МАТЕРИАЛЫ ДЕЛА ПИТТЕРСОНА",
        "source": "Папка Микки Питтерсона · полицейский участок",
        "description": "В папке находятся фотографии мест преступлений, посмертные снимки и копии удостоверений на разные имена. Под именами Стив Миллер, Хан Исыль и другими Лоран узнаёт одно и то же лицо — Чоэсо Таэнада.",
        "note": "Это одно из самых тревожных открытий расследования. Лоран видит материалы, связывающие Таэнаду с несколькими чужими личностями."
    },
}

default ms_evidence_found = []

init python:
    def ms_add_evidence(evidence_id, notify=True):
        """Adds a clue once to the current save and optionally notifies the player."""
        catalog = store.ms_evidence_catalog
        found = store.ms_evidence_found

        if evidence_id not in catalog:
            renpy.log("Unknown Memorial Stone evidence id: {}".format(evidence_id))
            return

        if evidence_id not in found:
            found.append(evidence_id)

            if notify:
                title = catalog[evidence_id]["title"]
                renpy.notify("Новая запись в материалах дела: {}".format(title))


screen ms_evidence_inventory():
    tag menu
    default selected_evidence = None

    if selected_evidence not in ms_evidence_found:
        if ms_evidence_found:
            $ selected_evidence = ms_evidence_found[0]
        else:
            $ selected_evidence = None

    use game_menu(_("Материалы дела"), scroll="viewport"):
        hbox:
            xfill True
            spacing 22

            # Левая колонка — только уже найденные предметы и сведения.
            frame:
                xsize 420
                ysize 690
                background Solid("#657d8c")
                padding (1, 1)

                frame:
                    xfill True
                    yfill True
                    background Solid("#0a1420f2")
                    padding (22, 20)

                    vbox:
                        xfill True
                        spacing 12

                        text _("АРХИВ УЛИК") style "ms_evidence_heading"
                        text "СОБРАНО: [len(ms_evidence_found)]" style "ms_evidence_count"
                        add Solid("#657d8c") xsize 370 ysize 1

                        if ms_evidence_found:
                            viewport:
                                xfill True
                                ysize 565
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                pagekeys True

                                vbox:
                                    spacing 9
                                    for evidence_id in ms_evidence_order:
                                        if evidence_id in ms_evidence_found:
                                            button:
                                                style "ms_evidence_item_button"
                                                selected (selected_evidence == evidence_id)
                                                action SetScreenVariable("selected_evidence", evidence_id)

                                                vbox:
                                                    xfill True
                                                    spacing 3
                                                    text ms_evidence_catalog[evidence_id]["title"] style "ms_evidence_item_title"
                                                    text ms_evidence_catalog[evidence_id]["kind"] style "ms_evidence_item_kind"
                        else:
                            null height 35
                            add "gui/memory_stone/decor/polaroid_evidence_stack.png" xysize (300, 210) xalign 0.5
                            text _("Пока здесь пусто.") style "ms_evidence_empty_title" xalign 0.5
                            text _("Найденные документы, предметы и важные наблюдения будут появляться в этом архиве.") style "ms_evidence_empty_text" xalign 0.5 text_align 0.5

            # Правая колонка — подробности выбранной записи.
            frame:
                xfill True
                ysize 690
                background Solid("#657d8c")
                padding (1, 1)

                frame:
                    xfill True
                    yfill True
                    background Solid("#0a1420f2")
                    padding (34, 28)

                    if selected_evidence is not None and selected_evidence in ms_evidence_found:
                        vbox:
                            xfill True
                            spacing 16

                            text ms_evidence_catalog[selected_evidence]["kind"] style "ms_evidence_detail_kind"
                            text ms_evidence_catalog[selected_evidence]["title"] style "ms_evidence_detail_title"
                            add Solid("#657d8c") xsize 780 ysize 1

                            if "image" in ms_evidence_catalog[selected_evidence]:
                                hbox:
                                    xfill True
                                    spacing 22

                                    vbox:
                                        xsize 430
                                        spacing 12
                                        text _("ИСТОЧНИК") style "ms_evidence_label"
                                        text ms_evidence_catalog[selected_evidence]["source"] style "ms_evidence_body" xmaximum 430
                                        text _("СОДЕРЖАНИЕ") style "ms_evidence_label"
                                        text ms_evidence_catalog[selected_evidence]["description"] style "ms_evidence_body" xmaximum 430

                                    frame:
                                        background Solid("#253542")
                                        padding (7, 7)
                                        yalign 0.0
                                        add Transform(ms_evidence_catalog[selected_evidence]["image"], xysize=(290, 164))
                            else:
                                vbox:
                                    spacing 12
                                    text _("ИСТОЧНИК") style "ms_evidence_label"
                                    text ms_evidence_catalog[selected_evidence]["source"] style "ms_evidence_body"
                                    text _("СОДЕРЖАНИЕ") style "ms_evidence_label"
                                    text ms_evidence_catalog[selected_evidence]["description"] style "ms_evidence_body"

                            text _("ЗАМЕТКА ЛОРАН") style "ms_evidence_label"
                            text ms_evidence_catalog[selected_evidence]["note"] style "ms_evidence_note"
                    else:
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 12
                            text _("ВЫБЕРИТЕ МАТЕРИАЛ") style "ms_evidence_heading" xalign 0.5
                            text _("Выберите запись слева, чтобы изучить подробности.") style "ms_evidence_empty_text" xalign 0.5 text_align 0.5


style ms_evidence_heading is gui_text:
    font gui.interface_text_font
    size 29
    color "#e0e8ed"
    outlines [(1, "#07101b", 0, 1)]

style ms_evidence_count is gui_text:
    font gui.interface_text_font
    size 17
    color "#9eafba"

style ms_evidence_item_button is button:
    xsize 370
    ysize 78
    padding (17, 8)
    background Frame("gui/memory_stone/buttons/action_secondary_[prefix_]background.png", Borders(55, 30, 55, 30), tile=False)

style ms_evidence_item_title is gui_text:
    font gui.interface_text_font
    size 19
    color "#d8e2e8"
    outlines [(1, "#07101b", 0, 1)]

style ms_evidence_item_kind is gui_text:
    font gui.interface_text_font
    size 13
    color "#8fa2af"

style ms_evidence_detail_kind is gui_text:
    font gui.interface_text_font
    size 17
    color "#8fa8b7"
    outlines [(1, "#07101b", 0, 1)]

style ms_evidence_detail_title is gui_text:
    font gui.interface_text_font
    size 34
    color "#edf2f4"
    outlines [(1, "#07101b", 0, 1)]

style ms_evidence_label is gui_text:
    font gui.interface_text_font
    size 16
    color "#8fa8b7"
    outlines [(1, "#07101b", 0, 1)]

style ms_evidence_body is gui_text:
    font gui.interface_text_font
    size 21
    color "#c6d1d8"
    xmaximum 780
    line_spacing 5

style ms_evidence_note is gui_text:
    font gui.interface_text_font
    size 20
    color "#d5c7a6"
    xmaximum 820
    line_spacing 5

style ms_evidence_empty_title is gui_text:
    font gui.interface_text_font
    size 24
    color "#dce5e9"

style ms_evidence_empty_text is gui_text:
    font gui.interface_text_font
    size 18
    color "#aebdc6"
    xmaximum 330


define ms_evidence_order = [
    "photo_cell",
    "mickey_case_fragment",
    "gladys_ambulance_form",
    "black_denim_fragment",
    "unlabelled_bottle",
    "clonazepam_printout",
    "morgue_autopsy_report",
    "gladys_preliminary_epicrisis",
    "gladys_toxicology_report",
    "gladys_trauma_report",
    "gladys_dna_samples",
    "grave_photo",
    "grave_kent",
    "grave_mikki",
]


define ms_evidence_catalog = {
    "photo_cell": {
        "image": "photo2",
        "thumb": "photo_cell",
        "title": "Фотография из изолятора",
        "kind": "ФОТОГРАФИЯ",
        "source": "Номер мотеля · моё покрывало",
        "description": "На снимке — я. Сижу в углу камеры, обхватив колени. Фотографировали изнутри изолятора. Под изображением от руки выведено: «КАЖЕТСЯ, У КОГО-ТО ПРОБЛЕМЫ =)». Я нашла фотографию на покрывале в номере уже после освобождения.",
        "note": "Кто сумел пронести фотоаппарат в камеру? Кто сделал этот снимок и как он оказался в моём номере?",
    },

    "mickey_case_fragment": {
        "image": "mikki",
        "thumb": "case_folder",
        "title": "Фрагмент дела Микки Питтерсона",
        "kind": "УВИДЕННЫЙ ДОКУМЕНТ",
        "source": "Папка Кэмерона · автомобиль детектива",
        "description": "Я успела разглядеть фотографию изуродованного лица и машинописную запись: Микки Питтерсон. Дата смерти — 19.10.1996. Рид закрыл папку раньше, чем я смогла посмотреть остальные материалы.",
        "note": "Это первое подтверждение личности погибшего, из-за дела которого меня задержали. Саму папку я не забирала — только запомнила то, что успела увидеть.",
    },

    "gladys_ambulance_form": {
        "image": "ulika1",
        "thumb": "ambulance_form",
        "title": "Вызов скорой помощи: Глэдис Хэмсон",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Аптечка в подсобке мотеля",
        "description": "Бланк датирован 20.10.1996. Пациентка — Глэдис Хэмсон. Предварительный диагноз: острое желудочно-кишечное расстройство. В записи указаны рвота и спазмы. Это произошло за два дня до того, как Глэдис нашли мёртвой.",
        "note": "Симптомы могли появиться из-за отравления ещё до обнаружения тела. Но это только запись о вызове скорой, а не заключение эксперта.",
    },

    "black_denim_fragment": {
        "image": "ulika2",
        "thumb": "denim_fragment",
        "title": "Клочок чёрной джинсы",
        "kind": "ОБНАРУЖЕННЫЙ СЛЕД",
        "source": "Мусорные баки у мотеля",
        "description": "У мусорного бака я заметила небольшой клочок чёрной джинсовой ткани. В тот момент я его рассмотрела, но не забрала с собой.",
        "note": "Пока это просто замеченный след. Я не знаю, связан ли он с человеком в чёрной джинсовке, которого видела раньше.",
    },

    "unlabelled_bottle": {
        "image": "ulika3",
        "thumb": "empty_bottle",
        "title": "Бутылёк без этикетки",
        "kind": "ОБЪЕКТ ОСМОТРА",
        "source": "Полка с бытовой химией · подсобка мотеля",
        "description": "Небольшой пузырёк без этикетки. Жидкость пахнет знакомо, с оттенком муската. Я перевернула его и увидела на донышке маркировку: Южная Корея.",
        "note": "Я пока не знаю, что именно было внутри. Бутылёк я осмотрела на месте — в тот момент я не забирала его с собой.",
    },

    "clonazepam_printout": {
        "image": "ulika4",
        "thumb": "printed_note",
        "title": "Распечатка о клоназепаме и алкоголе",
        "kind": "РАСПЕЧАТКА ИЗ ИНТЕРНЕТА",
        "source": "Мусорное ведро в подсобке мотеля",
        "description": "Рядом с пузырьком я нашла скомканный листок. В распечатке утверждается, что сочетание клоназепама с алкоголем может вызывать тяжёлые желудочно-кишечные расстройства, рвоту и спутанность сознания.",
        "note": "Это всего лишь распечатка из интернета, а не медицинское или токсикологическое заключение. Информацию ещё нужно проверить.",
    },

    "morgue_autopsy_report": {
        "image": "morg3",
        "thumb": "medical_report",
        "title": "Заключение патологоанатома",
        "kind": "СУДЕБНО-МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Папка с материалами вскрытия · морг Мемори Стоун",
        "description": "В официальном заключении ножевое ранение указано как причина смерти Глэдис Хэмсон. Я пролистала папку с материалами вскрытия, пытаясь найти что-нибудь, что объяснило бы её состояние до смерти.",
        "note": "Одно ножевое ранение не объясняет симптомы отравления и остальные повреждения, о которых говорится в приложениях к делу.",
    },

    "gladys_preliminary_epicrisis": {
        "image": "morg3",
        "thumb": "medical_report",
        "title": "Предварительный эпикриз Глэдис",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Папка с материалами вскрытия · морг",
        "description": "В записи о поступлении указаны симптомы острого отравления — рвота и спутанность сознания, — а также ушибленно-рваная рана на затылке. Я складываю факты в одну последовательность: сначала отравление, затем удар по голове и ножевое ранение.",
        "note": "Это моя версия, составленная по прочитанному документу. Последовательность событий пока не подтверждена окончательно.",
    },

    "gladys_toxicology_report": {
        "image": "morg3",
        "thumb": "medical_report",
        "title": "Токсикологическое заключение",
        "kind": "РЕЗУЛЬТАТЫ АНАЛИЗОВ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Я нахожу в приложениях результаты токсикологии. Там указаны следы отравления и сложное химическое название вещества, которое мне ничего не говорит.",
        "note": "Факт отравления подтверждается материалами токсикологии, но конкретное вещество я пока не могу определить.",
    },

    "gladys_trauma_report": {
        "image": "morg3",
        "thumb": "medical_report",
        "title": "Описание телесных повреждений",
        "kind": "СУДЕБНО-МЕДИЦИНСКОЕ ЗАКЛЮЧЕНИЕ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "На лице и предплечьях Глэдис я замечаю синяки. В документе также описаны множественные оскольчатые переломы рёбер. Судя по заключению, для таких повреждений потребовалась большая сила.",
        "note": "Эти травмы не похожи на последствия обычной рукопашной схватки с человеком комплекции Глэдис. Кто мог причинить ей такой вред?",
    },

    "gladys_dna_samples": {
        "image": "morg3",
        "thumb": "medical_report",
        "title": "Следы под ногтями Глэдис",
        "kind": "БИОЛОГИЧЕСКИЕ ОБРАЗЦЫ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Я читаю, что под ногтями Глэдис обнаружили клетки чужеродного эпителия и кровь. Образцы собрали и отправили на ДНК-экспертизу.",
        "note": "Похоже, Глэдис могла сопротивляться нападавшему. Но результатов ДНК-экспертизы в найденных мной материалах пока нет.",
    },

    "grave_photo": {
        "image": "gr_bag",
        "thumb": "grave_photo",
        "title": "Полароид Грейва",
        "kind": "УСТРОЙСТВО СЛЕЖКИ?",
        "source": "Сумка Грейва",
        "description": "Черт возьми ",
        "note": "Попа",
    },

    "grave_kent": {
        "image": "memory25",
        "thumb": "grave_kent",
        "title": "Подручный Грейва",
        "kind": "ПОДОЗРЕВАЕМЫЙ",
        "source": "Сумка Грейва",
        "description": "Черт возьми ",
        "note": "Попа",
    },

    "grave_mikki": {
        "image": "memory25",
        "thumb": "grave_mikki",
        "title": "Подручный Грейва - это Микки",
        "kind": "ОБНАРУЖЕННЫЙ СЛЕД",
        "source": "Сумка Грейва",
        "description": "Черт возьми ",
        "note": "Попа",
    },
}


default ms_evidence_found = []


define ms_evidence_item_ids = [
    "photo_cell", "mickey_case_fragment", "black_denim_fragment",
    "unlabelled_bottle", "powder_vial", "cameron_family_photo",
    "cameron_school_photo", "cameron_vhs_tape",
]

define ms_evidence_document_ids = [
    "gladys_ambulance_form", "clonazepam_printout", "morgue_autopsy_report",
    "gladys_preliminary_epicrisis", "gladys_toxicology_report", "gladys_trauma_report",
    "gladys_dna_samples", "cameron_dossier", "eleanor_letters",
    "cameron_psychiatrist_note", "cameron_house_plans", "cameron_career_documents",
    "taenada_identity_documents",
]


default ms_journal_found = ["intro"]


define ms_journal_order = [
    "intro",
    "motel_arrival",
    "first_night",
    "morning_after",
    "town_walk",
    "grave_encounter",
    "hospital",
    "police_interview",
    "cameron_house",
    "small_things",
]


define ms_journal_entries = {
    "intro": {
        "title": "Ну что, новая жизнь?",
        "when": "ДОРОГА В СИЭТЛ",
        "text": "Лол. Я завела дневник. Не уверена, что вообще умею их вести: обычно мои мысли превращаются в кашу ещё до того, как успеваю их сформулировать. Но новая жизнь, новая привычка — всё такое. Может, если записывать хотя бы самое важное, в голове станет немного тише.\n\nСейчас еду в Сиэтл. Сзади столько всего, что даже не хочется оглядываться. Впереди — неизвестно что. Наверное, это и называется начать сначала? Звучит красиво. Посмотрим, как оно будет на самом деле.\n\nЛадно. Первая запись сделана. Уже достижение."
    },

    "motel_arrival": {
        "title": "Пятьдесят баксов за уныние",
        "when": "МЕМОРИ СТОУН · МОТЕЛЬ",
        "text": "Мемори Стоун встретил меня так, будто я задолжала этому городу денег. Серое небо, облезлые стены и запах, который, кажется, въелся в саму мебель. Мотель ничуть не лучше.\n\nСтаруха за стойкой посмотрела на меня так, словно я лично испортила ей последние двадцать лет жизни. Пятьдесят долларов за сутки. За эти деньги номер хотя бы должен извиняться передо мной по утрам.\n\nЛадно. Крыша над головой есть. Дверь закрывается. Пока этого достаточно."
    },

    "first_night": {
        "title": "У меня паранойя или…",
        "when": "МОТЕЛЬ · ПОЗДНИЙ ВЕЧЕР",
        "text": "Я всё ещё не могу отделаться от ощущения, что за мной наблюдают. Стараюсь не смотреть на окно, но, конечно, именно туда всё время и смотрю. Очень умно, Лоран.\n\nНадо бы поспать. Завтра придётся снова идти в участок, разговаривать с людьми, которые уже решили, что я вру. Прекрасная перспектива.\n\nИ ещё: перестать проверять замок каждые пять минут. Хотя нет. Это как раз не переставать."
    },

    "morning_after": {
        "title": "Доброе утро, чёртова дыра",
        "when": "МЕМОРИ СТОУН · УТРО",
        "text": "Проснулась с ощущением, будто меня переехал грузовик, а потом вернулся проверить, хорошо ли получилось. Голова гудит, во рту пустыня, настроение соответствующее.\n\nСегодня снова участок. Нужно добиться хоть какого-то ответа, а не очередного взгляда в стиле «девушка, вам бы домой».\n\nКуплю кофе. Настоящий. Не эту коричневую воду из автомата, если здесь вообще есть что-то кроме коричневой воды."
    },

    "town_walk": {
        "title": "Город, который не старается понравиться",
        "when": "МЕМОРИ СТОУН · УЛИЦЫ",
        "text": "Я немного прошлась по городу. Здесь всё выглядит так, будто хорошее случилось очень давно, а потом все решили не обсуждать эту тему. Кирпичные здания, мокрый асфальт, люди, которые не смотрят друг на друга.\n\nСтранное место. Не могу сказать, что оно мне совсем чужое. Может, потому что я сама сейчас примерно в таком состоянии: снаружи ещё держусь, внутри давно нужен капитальный ремонт.\n\nНадо найти что-нибудь поесть. Кофе не считается едой, хотя я регулярно пытаюсь доказать обратное."
    },

    "grave_encounter": {
        "title": "Ненавижу неожиданности",
        "when": "МЕМОРИ СТОУН · ПОСЛЕ ВСТРЕЧИ",
        "text": "Сегодня я очень наглядно вспомнила, что иногда ноги соображают быстрее головы. Увидела его — и всё. Никаких мыслей, только желание оказаться где угодно, лишь бы не рядом.\n\nДо сих пор неприятно вспоминать, как я бежала. Ещё неприятнее — понимать, что это не закончилось, когда я оказалась за дверью.\n\nЕсли когда-нибудь я напишу книгу о своей жизни, это место будет называться «Как не умереть от одного взгляда». Бестселлер."
    },

    "hospital": {
        "title": "Больничная пижама мне не идёт",
        "when": "БОЛЬНИЦА · ПОСЛЕ ПРОБУЖДЕНИЯ",
        "text": "Очнулась в больнице. На мне чужая пижама, в голове туман, тело будто принадлежит кому-то, кто очень не любит меня. Самое мерзкое — не помнить кусок собственного дня.\n\nКэмерон задаёт вопросы так, словно уже знает ответы. Иногда мне кажется, что он смотрит не на меня, а на какую-то папку у себя в голове, где всё давно разложено по полочкам.\n\nХочу обратно в свою одежду. И в свой номер. Хотя, если честно, ни то ни другое не звучит особенно уютно."
    },

    "police_interview": {
        "title": "Разговор по душам, ага",
        "when": "ПОЛИЦЕЙСКИЙ УЧАСТОК",
        "text": "У Рида талант превращать обычный разговор в допрос, даже когда он делает вид, что просто интересуется моим самочувствием. Каждое слово будто проверяет на прочность.\n\nЯ не знаю, чего от него ждать. Иногда он кажется единственным человеком, который хотя бы пытается разобраться. А через минуту — тем, кто охотнее всех поверит в мою виновность.\n\nНе доверять. Не расслабляться. И, пожалуйста, не говорить вслух всё, что приходит в голову. Последний пункт особенно сложный."
    },

    "cameron_house": {
        "title": "У каждого есть закрытые двери",
        "when": "ДОМ КЭМЕРОНА РИДА",
        "text": "Сегодня я увидела немного больше того, что Кэмерон обычно прячет за своим ровным голосом. Дом, вещи, фотографии — всё это говорит о человеке иногда громче, чем он сам.\n\nНе уверена, что имею право делать выводы. Но ощущение такое, будто я случайно открыла дверь в комнату, куда меня никто не приглашал. И теперь уже не могу сделать вид, что ничего не увидела.\n\nНужно держать дистанцию. С людьми, у которых слишком много секретов, это обычно полезно."
    },

    "small_things": {
        "title": "ВАЖНОЕ. ОЧЕНЬ. СПИСОК.",
        "when": "ЛИЧНОЕ · НЕ ПО ТЕМЕ ДЕЛА",
        "text": "НЕ ЗАБЫТЬ КУПИТЬ СИГАРЕТЫЫЫ!!!\n\nИ кофе. Нормальный. Если найду.\n\nПостирать футболку.\nПозвонить…\nКупить жвачку.\n\nИ перестать записывать сюда списки, как будто у меня внезапно появилась организованная жизнь."
    },
}


################################################################################
## СТИЛИ ДНЕВНИКА И ПОЛОС ПРОКРУТКИ.
################################################################################

init -5:

    # Полупрозрачные карточки дневника.

    style ms_diary_entry_button:
        background Solid("#17232cbb")
        hover_background Solid("#34434dbb")
        selected_background Solid("#46545dbb")
        padding (14, 9)

    style ms_diary_entry_title:
        font "fonts/beer money.ttf"
        size 18
        color "#d2dce2"
        kerning 2.0

    style ms_diary_entry_date:
        font "fonts/Makan Hati.ttf"
        size 12
        kerning 2.0
        color "#91a3ae"

    # Неброский вертикальный бегунок.
    # Стиль применяется только к viewport, где явно указаны
    # соответствующие vscrollbar_* свойства.

    style ms_archive_vscrollbar is vscrollbar:
        xsize 6
        base_bar Solid("#71808a30")
        thumb Solid("#aebbc477")
        hover_thumb Solid("#d0dbe0bb")
        unscrollable "hide"


init python:

    def ms_add_journal(entry_id):
        """Unlock a personal diary entry once; unrelated to evidence collection."""

        if entry_id not in store.ms_journal_entries:
            renpy.log("Unknown Memory Stone journal entry: {}".format(entry_id))
            return

        if entry_id not in store.ms_journal_found:
            store.ms_journal_found.append(entry_id)


    def ms_add_evidence(evidence_id, notify=True):
        """Add a discovered clue once; the list is stored in the current save."""

        catalog = store.ms_evidence_catalog
        found = store.ms_evidence_found

        if evidence_id not in catalog:
            renpy.log("Unknown Memory Stone evidence id: {}".format(evidence_id))
            return

        if evidence_id not in found:
            found.append(evidence_id)

            if notify:
                title = catalog[evidence_id]["title"]
                renpy.notify("Новая улика: {}".format(title))


    def ms_evidence_preview(evidence_id, large=False):
        item = store.ms_evidence_catalog[evidence_id]

        # The right-hand detail card shows the original scene/evidence image.
        # Grid cells always use a dedicated miniature, never the full scene.

        if large and item.get("image"):
            return Transform(item["image"], xysize=(278, 156), fit="contain")

        thumb = item.get("thumb", "document")
        thumbnail = "gui/memory_stone/inventory/items/{}.png".format(thumb)

        return Transform(thumbnail, xysize=(112, 112), fit="contain")


    def ms_evidence_filtered_ids(tab_name="evidence"):
        return [
            eid for eid in store.ms_evidence_order
            if eid in store.ms_evidence_found
        ]


    def ms_evidence_page_ids(page, page_size=12, tab_name="evidence"):
        filtered = ms_evidence_filtered_ids(tab_name)
        start = page * page_size

        return filtered[start:start + page_size]


    # Функция отображения фотоплёнки отношений.

    def ms_film_relationship(base, revealed, value, maximum=7):
        maximum = float(maximum)
        value = max(0.0, min(maximum, float(value)))

        reveal_width = int(345 * value / maximum)

        if reveal_width <= 0:
            return Transform(base, xysize=(345, 41))

        return Composite(
            (345, 41),
            (0, 0), Transform(base, xysize=(345, 41)),
            (0, 0), Crop(
                (0, 0, reveal_width, 41),
                Transform(revealed, xysize=(345, 41))
            )
        )


    def ms_way_relationship(value):

        value = int(value)

        base = Transform(
            "gui/memory_stone/inventory/films/film2.png",
            xysize=(280, 41)
        )

        if value == 0:
            return base

        way = Transform(
            "gui/memory_stone/inventory/films/way.png",
            xysize=(280, 41)
        )

        if value < 0:
            # Бабочки слева, правая половина остаётся пустой.
            return Composite(
                (280, 41),
                (0, 0), base,
                (0, 0), Crop((0, 0, 140, 41), way)
            )

        else:
            # Огонь справа, левая половина остаётся пустой.
            return Composite(
                (280, 41),
                (0, 0), Crop((0, 0, 140, 41), base),
                (140, 0), Crop((140, 0, 140, 41), way)
            )


image ms_film_kamer = "gui/memory_stone/inventory/films/film.png"
image ms_film_kamer_full = "gui/memory_stone/inventory/films/kameron_film_full.png"

image ms_film_grave = "gui/memory_stone/inventory/films/film.png"
image ms_film_grave_full = "gui/memory_stone/inventory/films/grave_film_full.png"

image ms_film_taenada = "gui/memory_stone/inventory/films/film.png"
image ms_film_taenada_full = "gui/memory_stone/inventory/films/taenada_film_full.png"


init 20 python:

    if "ms_inventory_launcher" not in config.overlay_screens:
        config.overlay_screens.append("ms_inventory_launcher")


screen ms_inventory_launcher():

    zorder 120

    if not main_menu and renpy.get_screen("game_menu") is None and renpy.get_screen("ms_evidence_inventory") is None:

        key "K_i" action Show("ms_evidence_inventory")

        imagebutton:
            xpos 1630
            ypos 820
            idle "gui/memory_stone/icons/backpack_inventory.png"
            hover "gui/memory_stone/icons/backpack_inventory.png"
            action Show("ms_evidence_inventory")
            tooltip "Инвентарь улик ([len(ms_evidence_found)])"


screen ms_evidence_inventory():

    modal True
    zorder 220

    default inventory_tab = "evidence"
    default inventory_page = 0
    default inventory_selected = None
    default journal_selected = None

    $ page_size = 6
    $ filtered_items = ms_evidence_filtered_ids()
    $ total_pages = max(1, (len(filtered_items) + page_size - 1) // page_size)

    if inventory_page >= total_pages:
        $ inventory_page = total_pages - 1

    $ page_items = ms_evidence_page_ids(inventory_page, page_size)

    # Ничего не показываем справа, пока игрок сам не выберет улику.
    $ selected_id = inventory_selected if inventory_selected in page_items else None

    $ journal_items = [eid for eid in ms_journal_order if eid in ms_journal_found]

    $ journal_selected_id = journal_selected if journal_selected in journal_items else (journal_items[-1] if journal_items else None)

    add Solid("#050910c9")

    frame:

        xsize 1120
        ysize 840
        xalign 0.5
        yalign 0.5
        padding (0, 0)

        background (
            "gui/memory_stone/inventory/archive_panel_clean.png"
            if inventory_tab == "bonds"
            else "gui/memory_stone/inventory/archive_panel.png"
        )

        fixed:

            xsize 1120
            ysize 840

            # Кнопка закрытия нарисована двумя линиями, а не символом шрифта:
            # так вместо крестика не появится квадрат из-за отсутствующего глифа.
            button:

                xpos 1028
                ypos 99
                xsize 42
                ysize 42
                padding (0, 0)

                background None
                hover_background None

                action Hide("ms_evidence_inventory")

                fixed:

                    xsize 42
                    ysize 42

                    add Transform(
                        Solid("#97907bc9"),
                        xysize=(3, 25),
                        rotate=45
                    ):
                        xalign 0.5
                        yalign 0.5

                    add Transform(
                        Solid("#97907bc9"),
                        xysize=(3, 25),
                        rotate=-45
                    ):
                        xalign 0.5
                        yalign 0.5


            # ВКЛАДКИ.

            button:

                xpos 606
                ypos 59
                xsize 130
                ysize 52
                padding (0, 0)

                background "gui/memory_stone/inventory/tab_idle.png"
                hover_background "gui/memory_stone/inventory/tab_hover.png"
                selected_background "gui/memory_stone/inventory/tab_selected.png"

                selected (inventory_tab == "evidence")

                action [
                    SetScreenVariable("inventory_tab", "evidence"),
                    SetScreenVariable("inventory_page", 0),
                    SetScreenVariable("inventory_selected", None)
                ]

                text "УЛИКИ":

                    xalign 0.5
                    yalign 0.5
                    size 20
                    font "fonts/beer money.ttf"
                    kerning 2.0
                    color "#9b9fa2"


            button:

                xpos 746
                ypos 59
                xsize 130
                ysize 52
                padding (0, 0)

                background "gui/memory_stone/inventory/tab_idle.png"
                hover_background "gui/memory_stone/inventory/tab_hover.png"
                selected_background "gui/memory_stone/inventory/tab_selected.png"

                selected (inventory_tab == "bonds")

                action [
                    SetScreenVariable("inventory_tab", "bonds"),
                    SetScreenVariable("inventory_page", 0)
                ]

                text "СВЯЗИ":

                    xalign 0.5
                    yalign 0.5
                    size 20
                    font "fonts/beer money.ttf"
                    kerning 2.0
                    color "#9b9fa2"


            button:

                xpos 886
                ypos 59
                xsize 130
                ysize 52
                padding (0, 0)

                background "gui/memory_stone/inventory/tab_idle.png"
                hover_background "gui/memory_stone/inventory/tab_hover.png"
                selected_background "gui/memory_stone/inventory/tab_selected.png"

                selected (inventory_tab == "journal")

                action [
                    SetScreenVariable("inventory_tab", "journal"),
                    SetScreenVariable("inventory_page", 0)
                ]

                text "ДНЕВНИК":

                    xalign 0.5
                    yalign 0.5
                    size 20
                    font "fonts/beer money.ttf"
                    kerning 2.0
                    color "#9b9fa2"


            ####################################################################
            ## ВКЛАДКА УЛИК.
            ####################################################################

            if inventory_tab == "evidence":

                text "МАТЕРИАЛЫ ДЕЛА":

                    xpos 206
                    ypos 164
                    size 30
                    color "#96a5b0"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                grid 2 3:

                    xpos 206
                    ypos 215
                    spacing 12

                    for slot_index in range(page_size):

                        if slot_index < len(page_items):

                            $ evidence_id = page_items[slot_index]

                            button:

                                xsize 130
                                ysize 130
                                padding (0, 0)

                                background "gui/memory_stone/inventory/slot_idle.png"
                                hover_background "gui/memory_stone/inventory/slot_hover.png"
                                selected_background "gui/memory_stone/inventory/slot_selected.png"

                                selected (selected_id == evidence_id)

                                # Выбор происходит только по клику, не при наведении.
                                action SetScreenVariable("inventory_selected", evidence_id)

                                fixed:

                                    xsize 130
                                    ysize 130

                                    add ms_evidence_preview(evidence_id):

                                        xalign 0.5
                                        yalign 0.5

                        else:

                            frame:

                                xsize 130
                                ysize 130
                                padding (0, 0)

                                background "gui/memory_stone/inventory/slot_empty.png"

                                null


                if selected_id:

                    text ms_evidence_catalog[selected_id]["kind"]:

                        xpos 634
                        ypos 164
                        xmaximum 310
                        size 22
                        color "#9baab4"
                        font "fonts/beer money.ttf"
                        kerning 2.0


                    text ms_evidence_catalog[selected_id]["title"]:

                        xpos 634
                        ypos 375
                        xmaximum 310
                        size 18
                        color "#7e8d95"
                        font "fonts/Makan Hati.ttf"
                        kerning 2.0


                    fixed:

                        xpos 634
                        ypos 203
                        xsize 300
                        ysize 169

                        add ms_evidence_preview(selected_id, large=True):

                            xpos 11
                            ypos 6

                        add Transform(
                            "gui/memory_stone/inventory/detail_photo_frame.png",
                            xysize=(300, 169)
                        )


                    text "ОПИСАНИЕ":

                        xpos 634
                        ypos 402
                        size 26
                        color "#91a1ac"
                        font "fonts/beer money.ttf"
                        kerning 2.0


                    viewport:

                        xpos 634
                        ypos 448
                        xsize 317
                        ysize 164

                        mousewheel True
                        draggable True
                        scrollbars "vertical"

                        vscrollbar_xsize 6
                        vscrollbar_base_bar Solid("#71808a30")
                        vscrollbar_thumb Solid("#aebbc477")
                        vscrollbar_hover_thumb Solid("#d0dbe0bb")
                        vscrollbar_unscrollable "hide"
                        side_spacing 6

                        vbox:

                            spacing 8

                            text ms_evidence_catalog[selected_id]["description"]:

                                size 20
                                color "#d0d8dd"
                                font "fonts/Makan Hati.ttf"
                                kerning 2.0
                                line_spacing 0
                                xmaximum 290


                            text "ЗАМЕТКИ":

                                size 22
                                color "#91a1ac"
                                font "fonts/beer money.ttf"
                                kerning 2.0


                            text ms_evidence_catalog[selected_id]["note"]:

                                size 20
                                color "#c2cdd4"
                                font "fonts/Makan Hati.ttf"
                                kerning 2.0
                                line_spacing 0
                                xmaximum 290


                    add "gui/memory_stone/inventory/archive_rule.png":

                        xpos 634
                        ypos 632
                        xsize 322
                        ysize 3


                    text "МЕСТО ОБНАРУЖЕНИЯ":

                        xpos 634
                        ypos 642
                        size 20
                        color "#91a1ac"
                        font "fonts/beer money.ttf"
                        kerning 2.0


                    text ms_evidence_catalog[selected_id]["source"]:

                        xpos 634
                        ypos 667
                        xmaximum 310
                        size 20
                        color "#d2dbe0"
                        font "fonts/Makan Hati.ttf"
                        kerning 2.0


                elif page_items:

                    # Улики уже есть, но правая панель остаётся пустой,
                    # пока игрок не нажмёт на одну из них слева.
                    text "ВЫБЕРИТЕ УЛИКУ":

                        xpos 749
                        ypos 350
                        xsize 290
                        text_align 0.5
                        size 22
                        color "#a7b3bb"
                        font "fonts/beer money.ttf"
                        kerning 2.0


                    text "НАЖМИТЕ НА ПРЕДМЕТ СЛЕВА, ЧТОБЫ ПРОЧИТАТЬ ЕГО ОПИСАНИЕ":

                        xpos 684
                        ypos 390
                        xsize 290
                        text_align 0.5
                        size 18
                        color "#82919a"
                        font "fonts/Makan Hati.ttf"
                        kerning 2.0


                else:

                    text "ПОКА НЕТ МАТЕРИАЛОВ":

                        xpos 749
                        ypos 350
                        xsize 290
                        text_align 0.5
                        size 20
                        color "#a7b3bb"
                        font "fonts/beer money.ttf"
                        kerning 2.0


                    text "НАЙДЕННЫЕ ПРЕДМЕТЫ И ДОКУМЕНТЫ ПОЯВЯТСЯ ЗДЕСЬ":

                        xpos 684
                        ypos 390
                        xsize 290
                        text_align 0.5
                        size 20
                        color "#82919a"
                        font "fonts/Makan Hati.ttf"
                        kerning 2.0


                text "НАЙДЕНО: [len(ms_evidence_found)] / [len(ms_evidence_order)]":

                    xpos 295
                    ypos 770
                    size 14
                    color "#a4b1b9"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


                imagebutton:

                    xpos 231
                    ypos 732

                    idle "gui/memory_stone/inventory/arrow_left.png"
                    hover "gui/memory_stone/inventory/arrow_left.png"
                    insensitive "gui/memory_stone/inventory/arrow_left.png"

                    xysize (38, 38)

                    sensitive inventory_page > 0

                    action [
                        SetScreenVariable("inventory_page", max(0, inventory_page - 1)),
                        SetScreenVariable("inventory_selected", None)
                    ]


                text "[inventory_page + 1] / [total_pages]":

                    xpos 343
                    ypos 742
                    xsize 86
                    text_align 0.5
                    size 18
                    color "#d0d9de"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


                imagebutton:

                    xpos 454
                    ypos 732

                    idle "gui/memory_stone/inventory/arrow_right.png"
                    hover "gui/memory_stone/inventory/arrow_right.png"
                    insensitive "gui/memory_stone/inventory/arrow_right.png"

                    xysize (38, 38)

                    sensitive inventory_page < total_pages - 1

                    action [
                        SetScreenVariable("inventory_page", min(total_pages - 1, inventory_page + 1)),
                        SetScreenVariable("inventory_selected", None)
                    ]


            ####################################################################
            ## ВКЛАДКА СВЯЗЕЙ.
            ####################################################################

            elif inventory_tab == "bonds":

                $ kamer_score = max(0, min(7, int(kamer)))
                $ grave_score = max(0, min(7, int(grave)))
                $ taenada_score = max(0, min(7, int(taenada)))

                text "НАСКОЛЬКО Я ИХ\n НЕНАВИЖУ!!!!":

                    xpos 194
                    ypos 145
                    size 32
                    color "#d0d9de"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                text "версия мемори сроун":

                    xpos 244
                    ypos 225
                    size 20
                    color "#8f9eaa"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


                # КЭМЕРОН РИД.

                text "КЭМЕРОН РИД":

                    xpos 150
                    ypos 258
                    size 22
                    color "#d5dee3"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                add ms_film_relationship(
                    "ms_film_kamer",
                    "ms_film_kamer_full",
                    kamer_score,
                    7
                ):

                    xpos 150
                    ypos 292


                # ГРЕЙВ.

                text "ГРЕЙВ":

                    xpos 150
                    ypos 358
                    size 22
                    color "#d5dee3"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                add ms_film_relationship(
                    "ms_film_grave",
                    "ms_film_grave_full",
                    grave_score,
                    7
                ):

                    xpos 150
                    ypos 392


                # ТАЭНАДА.

                text "ТАЭНАДА":

                    xpos 150
                    ypos 458
                    size 22
                    color "#d5dee3"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                add ms_film_relationship(
                    "ms_film_taenada",
                    "ms_film_taenada_full",
                    taenada_score,
                    7
                ):

                    xpos 150
                    ypos 492


                text "НАСКОЛЬКО МНЕ НАСРАТЬ":

                    xpos 178
                    ypos 539
                    size 22
                    color "#d5dee3"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                text "НЕ НАСРАТЬ":

                    xpos 150
                    ypos 577
                    size 14
                    color "#bdcbd3"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


                text "НАСРАТЬ":

                    xpos 410
                    ypos 577
                    size 14
                    color "#bdcbd3"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


                add ms_way_relationship(evil):

                    xpos 177
                    ypos 598


                text "стоит следить за словами???":

                    xpos 217
                    ypos 650
                    xsize 600
                    text_align 0.5
                    size 20
                    color "#81919d"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


            ####################################################################
            ## ВКЛАДКА ДНЕВНИКА.
            ####################################################################

            else:

                text "ЛИЧНЫЙ ДНЕВНИК":

                    xpos 206
                    ypos 189
                    size 22
                    color "#d0d9de"
                    font "fonts/beer money.ttf"
                    kerning 2.0


                text "ЗАПИСИ ПО ХОДУ СОБЫТИЙ":

                    xpos 206
                    ypos 218
                    size 14
                    color "#8f9eaa"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


                # СПИСОК ЗАПИСЕЙ.
                # Полупрозрачные карточки вместо обычных квадратных фонов.

                viewport:

                    xpos 150
                    ypos 248
                    xsize 338
                    ysize 462

                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vscrollbar_xsize 6
                    vscrollbar_base_bar Solid("#71808a30")
                    vscrollbar_thumb Solid("#aebbc477")
                    vscrollbar_hover_thumb Solid("#d0dbe0bb")
                    vscrollbar_unscrollable "hide"
                    side_spacing 6

                    vbox:

                        spacing 2

                        for journal_id in journal_items:

                            button:

                                xsize 326
                                ysize 90
                                padding (14, 9)

                                background Transform(
                                    "gui/memory_stone/inventory/diary_card_idle.png",
                                    xysize=(326, 90)
                                )

                                hover_background Transform(
                                    "gui/memory_stone/inventory/diary_card_hover.png",
                                    xysize=(326, 90)
                                )

                                selected_background Transform(
                                    "gui/memory_stone/inventory/diary_card_selected.png",
                                    xysize=(326, 90)
                                )

                                selected (journal_selected_id == journal_id)

                                action SetScreenVariable("journal_selected", journal_id)

                                fixed:

                                    xsize 298
                                    ysize 72

                                    add Solid("#91a3ae66"):

                                        xpos 0
                                        ypos 5
                                        xsize 2
                                        ysize 60

                                    vbox:

                                        xpos 13
                                        ypos 3
                                        spacing 1

                                        text ms_journal_entries[journal_id]["title"]:

                                            style "ms_diary_entry_title"
                                            xmaximum 278

                                        text ms_journal_entries[journal_id]["when"]:

                                            style "ms_diary_entry_date"


                # СОДЕРЖИМОЕ ВЫБРАННОЙ ЗАПИСИ.

                if journal_selected_id:

                    frame:

                        xpos 600
                        ypos 155
                        xsize 448
                        ysize 560
                        padding (26, 22)

                        background Transform(
                            "gui/memory_stone/inventory/diary_paper_background.png",
                            xysize=(448, 560)
                        )

                        vbox:

                            spacing 12

                            text "ЛИЧНАЯ ЗАПИСЬ":

                                size 14
                                color "#91a1ac"
                                font "fonts/beer money.ttf"
                                kerning 2.0


                            text ms_journal_entries[journal_selected_id]["title"]:

                                size 26
                                color "#e0e5e8"
                                font "fonts/Makan Hati.ttf"
                                kerning 2.0
                                xmaximum 448


                            text ms_journal_entries[journal_selected_id]["when"]:

                                size 24
                                color "#91a3ae"
                                font "fonts/Makan Hati.ttf"
                                kerning 2.0


                            add "gui/memory_stone/inventory/archive_rule.png":

                                xsize 393
                                ysize 3


                            viewport:

                                xsize 393
                                ysize 396

                                mousewheel True
                                draggable True
                                scrollbars "vertical"

                                vscrollbar_xsize 6
                                vscrollbar_base_bar Solid("#71808a30")
                                vscrollbar_thumb Solid("#aebbc477")
                                vscrollbar_hover_thumb Solid("#d0dbe0bb")
                                vscrollbar_unscrollable "hide"
                                side_spacing 6

                                text ms_journal_entries[journal_selected_id]["text"]:

                                    size 24
                                    color "#d0d8dd"
                                    font "fonts/Makan Hati.ttf"
                                    kerning 2.0
                                    line_spacing 1
                                    xmaximum 365


                text "ЗАПИСЕЙ В ДНЕВНИКЕ: [len(journal_items)]":

                    xpos 206
                    ypos 737
                    size 16
                    color "#a4b1b9"
                    font "fonts/Makan Hati.ttf"
                    kerning 2.0


    key "K_ESCAPE" action Hide("ms_evidence_inventory")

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
    "powder_vial": {
        "image": "ulika4",
        "thumb": "powder_vial",
        "title": "Пузырёк с белым порошком",
        "kind": "ФИЗИЧЕСКАЯ УЛИКА",
        "source": "Мусорное ведро в подсобке мотеля",
        "description": "Я нашла маленький стеклянный пузырёк со стёртой этикеткой среди мелкого мусора под столом. На дне осталось немного белого порошка.",
        "note": "Я связываю эту находку с возможным отравлением Глэдис, но не знаю, что это за порошок. Его состав ещё нужно установить.",
    },
    "clonazepam_printout": {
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
        "thumb": "medical_form",
        "title": "Предварительный эпикриз Глэдис",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Папка с материалами вскрытия · морг",
        "description": "В записи о поступлении указаны симптомы острого отравления — рвота и спутанность сознания, — а также ушибленно-рваная рана на затылке. Я складываю факты в одну последовательность: сначала отравление, затем удар по голове и ножевое ранение.",
        "note": "Это моя версия, составленная по прочитанному документу. Последовательность событий пока не подтверждена окончательно.",
    },
    "gladys_toxicology_report": {
        "image": "morg3",
        "thumb": "toxicology_tube",
        "title": "Токсикологическое заключение",
        "kind": "РЕЗУЛЬТАТЫ АНАЛИЗОВ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Я нахожу в приложениях результаты токсикологии. Там указаны следы отравления и сложное химическое название вещества, которое мне ничего не говорит.",
        "note": "Факт отравления подтверждается материалами токсикологии, но конкретное вещество я пока не могу определить.",
    },
    "gladys_trauma_report": {
        "image": "morg3",
        "thumb": "body_chart",
        "title": "Описание телесных повреждений",
        "kind": "СУДЕБНО-МЕДИЦИНСКОЕ ЗАКЛЮЧЕНИЕ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "На лице и предплечьях Глэдис я замечаю синяки. В документе также описаны множественные оскольчатые переломы рёбер. Судя по заключению, для таких повреждений потребовалась большая сила.",
        "note": "Эти травмы не похожи на последствия обычной рукопашной схватки с человеком комплекции Глэдис. Кто мог причинить ей такой вред?",
    },
    "gladys_dna_samples": {
        "image": "morg3",
        "thumb": "dna_sample",
        "title": "Следы под ногтями Глэдис",
        "kind": "БИОЛОГИЧЕСКИЕ ОБРАЗЦЫ",
        "source": "Приложения к заключению о вскрытии · морг",
        "description": "Я читаю, что под ногтями Глэдис обнаружили клетки чужеродного эпителия и кровь. Образцы собрали и отправили на ДНК-экспертизу.",
        "note": "Похоже, Глэдис могла сопротивляться нападавшему. Но результатов ДНК-экспертизы в найденных мной материалах пока нет.",
    },
    "cameron_dossier": {
        "thumb": "dossier",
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
        "thumb": "doctor_note",
        "title": "Справка частного психиатра",
        "kind": "МЕДИЦИНСКИЙ ДОКУМЕНТ",
        "source": "Аптечка в доме Кэмерона",
        "description": "Под упаковкой препарата «Ситалопрам» я нахожу справку частного психиатра из Сиэтла. В ней есть рекомендация избегать триггерных сред.",
        "note": "Я начинаю делать выводы о состоянии Кэмерона, но сама справка не раскрывает диагноз. Одной этой бумаги недостаточно, чтобы понять, что с ним происходит.",
    },
    "cameron_family_photo": {
        "thumb": "family_photo",
        "title": "Семейная фотография Ридов",
        "kind": "ФОТОГРАФИЯ",
        "source": "Коробка в гардеробной Кэмерона",
        "description": "На снимке — строгий мужчина, женщина и трое детей. Кэмерону около двенадцати. Я переворачиваю фотографию и вижу дату: 20.07.1978.",
        "note": "У него была семья и собственная жизнь в Мемори Стоун задолго до нынешнего расследования. Этот город связан с ним гораздо глубже, чем я думала.",
    },
    "cameron_school_photo": {
        "thumb": "school_photo",
        "title": "Фотография школьной команды",
        "kind": "ФОТОГРАФИЯ",
        "source": "Коробка в гардеробной Кэмерона",
        "description": "Я нахожу фотографию школьной команды: футболисты в одинаковой форме, рядом чирлидерши. На растяжке за их спинами написано: «Школа Мемори Стоун».",
        "note": "Теперь я знаю, что Кэмерон вырос здесь. Его связь с городом гораздо глубже, чем временное назначение детектива.",
    },
    "cameron_house_plans": {
        "thumb": "blueprints",
        "title": "Чертежи дома с пометками",
        "kind": "ЛИЧНЫЕ ЗАПИСИ",
        "source": "Запертый ящик в гардеробной Кэмерона",
        "description": "Я вскрываю скрепкой запертый ящик и нахожу архитектурные планы дома. Это не оригиналы, а собственные чертежи Рида. Красной пастой он исписал их словами: «Снести стену, перегородку, крыльцо», «Избавиться», «Сжечь».",
        "note": "Похоже, он мысленно разрушал этот дом — место, которое воспринимает как тюрьму. Но так и не смог уйти от него.",
    },
    "cameron_career_documents": {
        "thumb": "police_credentials",
        "title": "Документы из полицейской академии",
        "kind": "СЛУЖЕБНЫЕ ДОКУМЕНТЫ",
        "source": "Коробка в нижнем ящике гардеробной",
        "description": "Рядом с бейсболкой полицейской академии я нахожу приказ о назначении Кэмерона старшим детективом, распечатку новости о его провале и приказ о временном переводе в Мемори Стоун.",
        "note": "Теперь мне понятнее, почему он оказался здесь. Судя по документам, перевод стал для него болезненным ударом по карьере.",
    },
    "cameron_vhs_tape": {
        "thumb": "vhs_tape",
        "title": "Видеокассета «МЫ. 1990»",
        "kind": "ВИДЕОЗАПИСЬ",
        "source": "Коробка с VHS-кассетами в доме Кэмерона",
        "description": "На самодельной наклейке одной из кассет размашистым почерком выведено: «МЫ. 1990». Я нахожу её среди других записей. Пока я не знаю, что именно записано на плёнке.",
        "note": "Что скрывается на этой записи? И почему на кассете написано именно «МЫ»?",
    },
    "taenada_identity_documents": {
        "thumb": "identity_documents",
        "title": "Документы с лицом Таэнады",
        "kind": "МАТЕРИАЛЫ ДЕЛА ПИТТЕРСОНА",
        "source": "Папка Микки Питтерсона · полицейский участок",
        "description": "В папке я нахожу фотографии мест преступлений, посмертные снимки и копии удостоверений на разные имена. Под именами Стив Миллер, Хан Исыль и другими я узнаю одно и то же лицо — Чоэсо Таэнада.",
        "note": "Это одно из самых тревожных открытий. Почему лицо Таэнады появляется в материалах, связанных с несколькими чужими личностями? И что именно я сейчас увидела?",
    },
}

default ms_evidence_found = []

# Three tabs mirror the reference: physical items, all clues, and documents.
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



# Chronological personal diary entries. "intro" is always open; clues unlock the following entries.
define ms_journal_entries = {'intro': {'title': 'Ну что, новая жизнь?', 'when': 'ДОРОГА В СИЭТЛ', 'text': 'Лол. Я завела дневник. Не уверена, что вообще умею их вести: обычно мои мысли превращаются в кашу ещё до того, как я успеваю их сформулировать. Но новая жизнь, новая привычка — всё такое. Может, если записывать хотя бы самое важное, в голове станет немного тише.\n\nСейчас еду в Сиэтл. Сзади столько всего, что даже не хочется оглядываться. Впереди — неизвестно что. Наверное, это и называется начать сначала? Звучит красиво. Посмотрим, как оно будет на самом деле.\n\nЛадно. Первая запись сделана. Уже достижение.'}, 'photo_cell': {'title': 'Это что, фотография из камеры?!', 'when': 'ПОСЛЕ ОСВОБОЖДЕНИЯ · НОМЕР МОТЕЛЯ', 'text': 'Я вообще не знаю, сколько просидела в этой камере. Время там будто перестало существовать. Только добралась до номера, закрыла дверь и подумала, что хотя бы сейчас можно выдохнуть.\n\nАга. Конечно. На покрывале лежит фотография. МОЯ фотография. Я сижу в углу изолятора, снятая будто изнутри камеры. И подпись: «КАЖЕТСЯ, У КОГО-ТО ПРОБЛЕМЫ =)».\n\nЧто за чёрт? Кто сделал этот снимок? Как он оказался здесь? Это убийца? Он следил за мной всё это время? Или кто-то специально хочет, чтобы я так думала? Я только приехала, а у меня уже ощущение, что за мной наблюдают. Отличное начало новой жизни.'}, 'mickey_case_fragment': {'title': 'Микки Питтерсон. Кто он?', 'when': 'АВТОМОБИЛЬ КЭМЕРОНА', 'text': 'Успела заглянуть в папку Рида. Он захлопнул её почти сразу, но я разглядела имя — Микки Питтерсон — и дату смерти: 19 октября 1996-го. Рид явно не собирался показывать мне эти материалы. Теперь мне хочется знать, что там ещё и почему это дело так важно.'}, 'gladys_ambulance_form': {'title': 'Глэдис уже вызывала скорую', 'when': 'ПОДСОБКА МОТЕЛЯ', 'text': 'Нашла бланк вызова скорой на имя Глэдис Хэмсон. Двадцатое октября — за два дня до того, как её нашли мёртвой. В записи рвота и сильные спазмы. Может, это ничего не значит. Но теперь я не могу просто выкинуть эту бумагу из головы.'}, 'black_denim_fragment': {'title': 'Кусок чёрной джинсы', 'when': 'МУСОРНЫЕ БАКИ У МОТЕЛЯ', 'text': 'Возле баков попался клочок чёрной джинсовой ткани. Мелочь, которую легко принять за мусор. Я его не забрала, так что теперь могу только надеяться, что правильно запомнила, где он лежал. Не знаю, связан ли он с тем человеком в чёрной джинсовке или это чужая вещь.'}, 'unlabelled_bottle': {'title': 'Бутылёк с запахом муската', 'when': 'ПОДСОБКА МОТЕЛЯ', 'text': 'На полке стоял маленький бутылёк без этикетки. Жидкость пахнет странно, но будто знакомо — мускатом. На донышке маркировка: Южная Корея. Может, обычная бытовая химия. Может, нет. После всего случившегося даже обычный пузырёк выглядит подозрительно.'}, 'powder_vial': {'title': 'Что за белый порошок?', 'when': 'ПОДСОБКА МОТЕЛЯ', 'text': 'В мусорном ведре нашёлся небольшой стеклянный пузырёк. Этикетка почти стёрта, на дне осталось немного белого порошка. Не знаю, что внутри и связано ли это с Глэдис. Но теперь у меня ещё один вопрос, на который никто не спешит отвечать.'}, 'clonazepam_printout': {'title': 'Распечатка про клоназепам', 'when': 'МУСОРНОЕ ВЕДРО · ПОДСОБКА', 'text': 'Рядом с пузырьком была скомканная распечатка про клоназепам и алкоголь. В ней перечислены неприятные последствия такого сочетания. Совпадение? Возможно. Но бумага лежала рядом с бутылочком. Это зацепка, но пока не доказательство.'}, 'morgue_autopsy_report': {'title': 'Причина смерти — ножевое ранение', 'when': 'МОРГ · МАТЕРИАЛЫ ВСКРЫТИЯ', 'text': 'В заключении патологоанатома причиной смерти Глэдис указано ножевое ранение. Я перечитала эту строчку несколько раз. Но если всё было так просто, зачем остальные бумаги? Официальная формулировка отвечает только на один вопрос и оставляет ещё десяток.'}, 'gladys_preliminary_epicrisis': {'title': 'Сначала было отравление?', 'when': 'МОРГ · ПРЕДВАРИТЕЛЬНЫЙ ЭПИКРИЗ', 'text': 'В эпикризе снова упоминаются рвота и спутанность сознания. Ещё — рана на затылке. Я пытаюсь представить, что случилось сначала, но это пока только моя версия. Нужно перестать собирать теории раньше фактов.'}, 'gladys_toxicology_report': {'title': 'Отравление подтвердилось', 'when': 'МОРГ · ТОКСИКОЛОГИЯ', 'text': 'В приложениях к вскрытию нашлись результаты токсикологии. Там действительно указаны следы отравления. Значит, это не просто чья-то догадка. Название вещества я толком не запомнила, но теперь ясно: Глэдис была отравлена. Кто и зачем — другой вопрос.'}, 'gladys_trauma_report': {'title': 'С ней обошлись жестоко', 'when': 'МОРГ · ОПИСАНИЕ ПОВРЕЖДЕНИЙ', 'text': 'В документе перечислены синяки, повреждения лица и предплечий, множественные переломы рёбер. Я ожидала сухой медицинский текст, но всё равно не была готова к тому, насколько страшно это выглядит на бумаге. Кто мог сделать такое с человеком?'}, 'gladys_dna_samples': {'title': 'Она пыталась защититься', 'when': 'МОРГ · БИОЛОГИЧЕСКИЕ ОБРАЗЦЫ', 'text': 'Под ногтями Глэдис нашли чужие клетки и кровь. Образцы отправили на ДНК-экспертизу. Значит, возможно, она сопротивлялась. Если следы нападавшего сохранились, где результаты? Удалось ли установить, кому они принадлежат?'}, 'cameron_dossier': {'title': 'Почему у Рида есть папка на меня?', 'when': 'ДОМ КЭМЕРОНА · РАБОЧИЙ СТОЛ', 'text': 'В нижнем ящике стола я нашла целое досье на себя. Не пару случайных заметок — папку, которую кто-то специально собирал. Рид занимался мной не только в рамках официального дела. Как давно? И почему хранит всё это у себя дома?'}, 'eleanor_letters': {'title': 'Кто такая Элеонора?', 'when': 'ДОМ КЭМЕРОНА · ПИСЬМА', 'text': 'Нашла два письма от Элеоноры Рид. Она зовёт его «Кэми», просит позвонить и пишет, что ей одиноко без семьи. У Кэмерона есть жизнь, о которой он почти не говорит. И человек в Сиэтле, который, похоже, всё ещё ждёт его.'}, 'cameron_psychiatrist_note': {'title': 'Справка из аптечки', 'when': 'ДОМ КЭМЕРОНА · АПТЕЧКА', 'text': 'Под упаковкой лекарства лежала справка частного психиатра. В ней есть рекомендация избегать определённых триггерных обстоятельств. Документ не даёт мне права делать выводы о диагнозе. Но похоже, у Кэмерона есть причины, о которых он не собирается рассказывать.'}, 'cameron_family_photo': {'title': 'Кэмерон. До всего этого', 'when': 'ДОМ КЭМЕРОНА · СТАРАЯ ФОТОГРАФИЯ', 'text': 'На снимке семья Ридов. Кэмерону здесь примерно двенадцать, на обороте дата — 20 июля 1978 года. На фотографии он совсем другой: не детектив, который всё время что-то скрывает, а обычный мальчишка со своей семьёй. Трудно совместить эти два образа.'}, 'cameron_school_photo': {'title': 'Он вырос в Мемори Стоун', 'when': 'ДОМ КЭМЕРОНА · ШКОЛЬНАЯ ФОТОГРАФИЯ', 'text': 'Нашла фотографию школьной команды с названием школы Мемори Стоун. Значит, Кэмерон не просто вернулся сюда по работе — он отсюда родом. Теперь понятнее, почему этот город так на него действует. Или мне только кажется, что я начинаю его понимать?'}, 'cameron_house_plans': {'title': '«Снести. Избавиться. Сжечь.»', 'when': 'ДОМ КЭМЕРОНА · ЧЕРТЕЖИ', 'text': 'В запертом ящике лежали планы дома, исписанные красной пастой: «Снести», «Избавиться», «Сжечь». Это совсем не похоже на обычные заметки о ремонте. Будто он пытался уничтожить этот дом хотя бы на бумаге. Что там произошло?'}, 'cameron_career_documents': {'title': 'Что случилось с его карьерой?', 'when': 'ДОМ КЭМЕРОНА · СЛУЖЕБНЫЕ ДОКУМЕНТЫ', 'text': 'Нашла документы из полицейской академии: назначение старшим детективом, новость о провале и приказ о переводе в Мемори Стоун. Похоже, с карьерой Кэмерона всё пошло не так, как он рассчитывал. Это может объяснить его закрытость, но не оправдывает всё остальное.'}, 'cameron_vhs_tape': {'title': '«МЫ. 1990»', 'when': 'ДОМ КЭМЕРОНА · КОРОБКА С КАССЕТАМИ', 'text': 'Среди кассет нашлась одна с наклейкой «МЫ. 1990». Всего два слова и год, но почему-то именно она зацепила сильнее остальных. Кто такие «мы»? Люди на старых фотографиях? Кто-то, кого больше нет рядом? Теперь мне очень хочется посмотреть запись.'}, 'taenada_identity_documents': {'title': 'Одно лицо. Несколько имён.', 'when': 'ПОЛИЦЕЙСКИЙ УЧАСТОК · ДЕЛО ПИТТЕРСОНА', 'text': 'В папке Микки Питтерсона лежали снимки и удостоверения на разные имена. Стив Миллер, Хан Исыль… И одно и то же лицо — Чоэсо Таэнада. Это уже не похоже на случайную путаницу. Сколько ещё имён у этого человека и что связывает все эти личности?'}}

init python:
    def ms_add_evidence(evidence_id, notify=True):
        """Add a discovered clue once; the list is stored in the current save."""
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
        # All discovered materials are shown together in the single Evidence tab.
        return [eid for eid in store.ms_evidence_order if eid in store.ms_evidence_found]

    def ms_evidence_page_ids(page, page_size=12, tab_name="evidence"):
        filtered = ms_evidence_filtered_ids(tab_name)
        start = page * page_size
        return filtered[start:start + page_size]

init 20 python:
    if "ms_inventory_launcher" not in config.overlay_screens:
        config.overlay_screens.append("ms_inventory_launcher")


# Inventory access: I key or the backpack icon already used by the project.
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

    $ page_size = 12
    $ filtered_items = ms_evidence_filtered_ids()
    $ total_pages = max(1, (len(filtered_items) + page_size - 1) // page_size)
    if inventory_page >= total_pages:
        $ inventory_page = total_pages - 1
    $ page_items = ms_evidence_page_ids(inventory_page, page_size)
    $ selected_id = inventory_selected if inventory_selected in page_items else (page_items[0] if page_items else None)
    $ journal_items = ["intro"] + [eid for eid in ms_evidence_order if eid in ms_evidence_found]
    $ journal_selected_id = journal_selected if journal_selected in journal_items else (journal_items[-1] if journal_items else None)

    # The game remains visible beneath a dark veil; the board itself stays compact and centered.
    add Solid("#050910c9")

    frame:
        xsize 1120
        ysize 840
        xalign 0.5
        yalign 0.5
        padding (0, 0)
        background ("gui/memory_stone/inventory/archive_panel_clean.png" if inventory_tab in ("bonds", "journal") else "gui/memory_stone/inventory/archive_panel.png")

        fixed:
            xsize 1120
            ysize 840

            textbutton "×":
                xpos 1040
                ypos 91
                xsize 42
                ysize 42
                text_size 32
                text_font "fonts/Spectral-Medium.ttf"
                text_color "#aebbc4"
                text_hover_color "#f0f3f5"
                background None
                action Hide("ms_evidence_inventory")

            # Three main sections: evidence, relationships and the heroine's diary.
            button:
                xpos 98
                ypos 115
                xsize 164
                ysize 50
                padding (0, 0)
                background "gui/memory_stone/inventory/tab_idle.png"
                hover_background "gui/memory_stone/inventory/tab_hover.png"
                selected_background "gui/memory_stone/inventory/tab_selected.png"
                selected (inventory_tab == "evidence")
                action [SetScreenVariable("inventory_tab", "evidence"), SetScreenVariable("inventory_page", 0), SetScreenVariable("inventory_selected", None)]
                text "УЛИКИ":
                    xalign 0.5
                    yalign 0.5
                    size 18
                    font "fonts/Spectral-Medium.ttf"
                    color "#cbd4da"
            button:
                xpos 272
                ypos 115
                xsize 164
                ysize 50
                padding (0, 0)
                background "gui/memory_stone/inventory/tab_idle.png"
                hover_background "gui/memory_stone/inventory/tab_hover.png"
                selected_background "gui/memory_stone/inventory/tab_selected.png"
                selected (inventory_tab == "bonds")
                action [SetScreenVariable("inventory_tab", "bonds"), SetScreenVariable("inventory_page", 0)]
                text "СВЯЗИ":
                    xalign 0.5
                    yalign 0.5
                    size 18
                    font "fonts/Spectral-Medium.ttf"
                    color "#cbd4da"
            button:
                xpos 446
                ypos 115
                xsize 164
                ysize 50
                padding (0, 0)
                background "gui/memory_stone/inventory/tab_idle.png"
                hover_background "gui/memory_stone/inventory/tab_hover.png"
                selected_background "gui/memory_stone/inventory/tab_selected.png"
                selected (inventory_tab == "journal")
                action [SetScreenVariable("inventory_tab", "journal"), SetScreenVariable("inventory_page", 0)]
                text "ДНЕВНИК":
                    xalign 0.5
                    yalign 0.5
                    size 18
                    font "fonts/Spectral-Medium.ttf"
                    color "#cbd4da"

            if inventory_tab == "evidence":
                text "МАТЕРИАЛЫ ДЕЛА":
                    xpos 100
                    ypos 189
                    size 18
                    color "#96a5b0"
                    font "fonts/Spectral-Medium.ttf"

                # One combined 4 x 3 grid for every kind of discovered evidence.
                grid 4 3:
                    xpos 116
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
                                hovered SetScreenVariable("inventory_selected", evidence_id)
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
                        xpos 733
                        ypos 190
                        xmaximum 310
                        size 18
                        color "#9baab4"
                        font "fonts/Spectral-Medium.ttf"
                    text ms_evidence_catalog[selected_id]["title"]:
                        xpos 733
                        ypos 207
                        xmaximum 310
                        size 21
                        color "#e0e5e8"
                        font "fonts/Spectral-Medium.ttf"
                    fixed:
                        xpos 746
                        ypos 257
                        xsize 300
                        ysize 169
                        add ms_evidence_preview(selected_id, large=True):
                            xpos 11
                            ypos 6
                        add Transform("gui/memory_stone/inventory/detail_photo_frame.png", xysize=(300, 169))

                    text "ОПИСАНИЕ":
                        xpos 733
                        ypos 438
                        size 18
                        color "#91a1ac"
                        font "fonts/Spectral-Medium.ttf"
                    viewport:
                        xpos 733
                        ypos 460
                        xsize 317
                        ysize 164
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vbox:
                            spacing 8
                            text ms_evidence_catalog[selected_id]["description"]:
                                size 18
                                color "#d0d8dd"
                                font "fonts/Spectral-Medium.ttf"
                                line_spacing 2
                                xmaximum 305
                            text "ЗАМЕТКИ":
                                size 18
                                color "#91a1ac"
                                font "fonts/Spectral-Medium.ttf"
                            text ms_evidence_catalog[selected_id]["note"]:
                                size 18
                                color "#c2cdd4"
                                font "fonts/Spectral-Medium.ttf"
                                line_spacing 2
                                xmaximum 305

                    add "gui/memory_stone/inventory/archive_rule.png":
                        xpos 733
                        ypos 632
                        xsize 322
                        ysize 3
                    text "МЕСТО ОБНАРУЖЕНИЯ":
                        xpos 733
                        ypos 642
                        size 18
                        color "#91a1ac"
                        font "fonts/Spectral-Medium.ttf"
                    text ms_evidence_catalog[selected_id]["source"]:
                        xpos 733
                        ypos 663
                        xmaximum 310
                        size 18
                        color "#d2dbe0"
                        font "fonts/Spectral-Medium.ttf"
                else:
                    text "ПОКА НЕТ МАТЕРИАЛОВ":
                        xpos 753
                        ypos 350
                        xsize 290
                        text_align 0.5
                        size 19
                        color "#a7b3bb"
                        font "fonts/Spectral-Medium.ttf"
                    text "НАЙДЕННЫЕ ПРЕДМЕТЫ И ДОКУМЕНТЫ ПОЯВЯТСЯ ЗДЕСЬ":
                        xpos 753
                        ypos 390
                        xsize 290
                        text_align 0.5
                        size 18
                        color "#82919a"
                        font "fonts/Spectral-Medium.ttf"

                text "НАЙДЕНО: [len(ms_evidence_found)] / [len(ms_evidence_order)]":
                    xpos 100
                    ypos 737
                    size 14
                    color "#a4b1b9"
                    font "fonts/Spectral-Medium.ttf"
                imagebutton:
                    xpos 306
                    ypos 724
                    idle "gui/memory_stone/inventory/arrow_left.png"
                    hover "gui/memory_stone/inventory/arrow_left.png"
                    insensitive "gui/memory_stone/inventory/arrow_left.png"
                    xysize (38, 38)
                    sensitive inventory_page > 0
                    action [SetScreenVariable("inventory_page", max(0, inventory_page - 1)), SetScreenVariable("inventory_selected", None)]
                text "[inventory_page + 1] / [total_pages]":
                    xpos 356
                    ypos 738
                    xsize 86
                    text_align 0.5
                    size 16
                    color "#d0d9de"
                    font "fonts/Spectral-Medium.ttf"
                imagebutton:
                    xpos 454
                    ypos 724
                    idle "gui/memory_stone/inventory/arrow_right.png"
                    hover "gui/memory_stone/inventory/arrow_right.png"
                    insensitive "gui/memory_stone/inventory/arrow_right.png"
                    xysize (38, 38)
                    sensitive inventory_page < total_pages - 1
                    action [SetScreenVariable("inventory_page", min(total_pages - 1, inventory_page + 1)), SetScreenVariable("inventory_selected", None)]

            elif inventory_tab == "bonds":
                # Real route variables drive the bars; raw point values stay hidden.
                $ kamer_score = max(0, min(7, int(kamer)))
                $ grave_score = max(0, min(6, int(grave)))
                $ taenada_score = max(0, min(7, int(taenada)))
                $ kamer_fill = int(790 * kamer_score / 7.0)
                $ grave_fill = int(790 * grave_score / 6.0)
                $ taenada_fill = int(790 * taenada_score / 7.0)
                $ moral_value = max(-10, min(10, int(evil)))
                $ moral_fill = int(abs(moral_value) * 28)

                text "ОТНОШЕНИЯ И ПУТЬ ГЕРОИНИ":
                    xpos 110
                    ypos 190
                    size 20
                    color "#d0d9de"
                    font "fonts/Spectral-Medium.ttf"
                text "МЕНЯЮТСЯ ПО ХОДУ ИСТОРИИ И ЗАВИСЯТ ОТ ТВОИХ РЕШЕНИЙ":
                    xpos 110
                    ypos 220
                    size 13
                    color "#8f9eaa"
                    font "fonts/Spectral-Medium.ttf"
                text "КЭМЕРОН РИД":
                    xpos 150
                    ypos 278
                    size 20
                    color "#d5dee3"
                    font "fonts/Spectral-Medium.ttf"
                frame:
                    xpos 150
                    ypos 312
                    xsize 790
                    ysize 15
                    padding (0, 0)
                    background Solid("#293743")
                    frame:
                        xsize kamer_fill
                        ysize 15
                        padding (0, 0)
                        background Solid("#a9bfca")
                text "ГРЕЙВ":
                    xpos 150
                    ypos 378
                    size 20
                    color "#d5dee3"
                    font "fonts/Spectral-Medium.ttf"
                frame:
                    xpos 150
                    ypos 412
                    xsize 790
                    ysize 15
                    padding (0, 0)
                    background Solid("#293743")
                    frame:
                        xsize grave_fill
                        ysize 15
                        padding (0, 0)
                        background Solid("#a9bfca")
                text "ТАЭНАДА":
                    xpos 150
                    ypos 478
                    size 20
                    color "#d5dee3"
                    font "fonts/Spectral-Medium.ttf"
                frame:
                    xpos 150
                    ypos 512
                    xsize 790
                    ysize 15
                    padding (0, 0)
                    background Solid("#293743")
                    frame:
                        xsize taenada_fill
                        ysize 15
                        padding (0, 0)
                        background Solid("#a9bfca")
                text "ПУТЬ ГЕРОИНИ":
                    xpos 150
                    ypos 592
                    size 20
                    color "#d5dee3"
                    font "fonts/Spectral-Medium.ttf"
                text "СВЕТ":
                    xpos 260
                    ypos 630
                    size 15
                    color "#bdcbd3"
                    font "fonts/Spectral-Medium.ttf"
                text "ТЬМА":
                    xpos 810
                    ypos 630
                    size 15
                    color "#bdcbd3"
                    font "fonts/Spectral-Medium.ttf"
                fixed:
                    xpos 260
                    ypos 660
                    xsize 600
                    ysize 18
                    add Solid("#293743") xysize (600, 18)
                    if moral_value < 0:
                        add Solid("#a9bfca") xpos (300 - moral_fill) ypos 0 xysize (moral_fill, 18)
                    elif moral_value > 0:
                        add Solid("#8e7777") xpos 300 ypos 0 xysize (moral_fill, 18)
                text "ПУТЬ ФОРМИРУЕТСЯ ТВОИМИ ПОСТУПКАМИ":
                    xpos 260
                    ypos 700
                    xsize 600
                    text_align 0.5
                    size 12
                    color "#81919d"
                    font "fonts/Spectral-Medium.ttf"
            else:
                # Diary entries appear chronologically as the heroine experiences events.
                text "ЛИЧНЫЙ ДНЕВНИК":
                    xpos 100
                    ypos 189
                    size 20
                    color "#d0d9de"
                    font "fonts/Spectral-Medium.ttf"
                text "ЗАПИСИ ПО ХОДУ СОБЫТИЙ":
                    xpos 100
                    ypos 218
                    size 13
                    color "#8f9eaa"
                    font "fonts/Spectral-Medium.ttf"
                viewport:
                    xpos 100
                    ypos 248
                    xsize 330
                    ysize 462
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 7
                        for journal_id in journal_items:
                            button:
                                xsize 305
                                ysize 68
                                padding (12, 7)
                                background Solid("#14202a")
                                hover_background Solid("#263744")
                                selected_background Solid("#304452")
                                selected (journal_selected_id == journal_id)
                                action SetScreenVariable("journal_selected", journal_id)
                                vbox:
                                    spacing 3
                                    text ms_journal_entries[journal_id]["title"]:
                                        size 16
                                        color "#d2dce2"
                                        font "fonts/Spectral-Medium.ttf"
                                        xmaximum 278
                                    text ms_journal_entries[journal_id]["when"]:
                                        size 11
                                        color "#91a3ae"
                                        font "fonts/Spectral-Medium.ttf"
                if journal_selected_id:
                    frame:
                        xpos 465
                        ypos 185
                        xsize 565
                        ysize 540
                        padding (26, 22)
                        background Solid("#101923d9")
                        vbox:
                            spacing 12
                            text "ЛИЧНАЯ ЗАПИСЬ":
                                size 13
                                color "#91a1ac"
                                font "fonts/Spectral-Medium.ttf"
                            text ms_journal_entries[journal_selected_id]["title"]:
                                size 24
                                color "#e0e5e8"
                                font "fonts/Spectral-Medium.ttf"
                                xmaximum 505
                            text ms_journal_entries[journal_selected_id]["when"]:
                                size 12
                                color "#91a3ae"
                                font "fonts/Spectral-Medium.ttf"
                            add "gui/memory_stone/inventory/archive_rule.png":
                                xsize 500
                                ysize 3
                            viewport:
                                xsize 500
                                ysize 385
                                mousewheel True
                                draggable True
                                scrollbars "vertical"
                                text ms_journal_entries[journal_selected_id]["text"]:
                                    size 19
                                    color "#d0d8dd"
                                    font "fonts/Spectral-Medium.ttf"
                                    line_spacing 4
                                    xmaximum 475
                text "ЗАПИСЕЙ В ДНЕВНИКЕ: [len(journal_items)]":
                    xpos 100
                    ypos 737
                    size 14
                    color "#a4b1b9"
                    font "fonts/Spectral-Medium.ttf"

    key "K_ESCAPE" action Hide("ms_evidence_inventory")


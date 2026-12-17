import asyncio
import os
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

load_dotenv()
MYTOKEN = os.getenv("token")
bot = Bot(token=MYTOKEN)
dp = Dispatcher()

questions_default_game = [
    {"question": "Сколько дней в неделе?", "answer": "7"},
    {"question": "Сколько месяцев в году?", "answer": "12"},
    {"question": "Сколько часов в сутках?", "answer": "24"},
    {"question": "Сколько минут в одном часе?", "answer": "60"},
    {"question": "Какой день недели идёт после понедельника?", "answer": "Вторник"},
    {"question": "Какое животное говорит «мяу»?", "answer": "Кошка"},
    {"question": "Какое животное говорит «гав»?", "answer": "Собака"},
    {"question": "Сколько ног у кошки?", "answer": "4"},
    {"question": "Сколько секунд в одной минуте?", "answer": "60"},
    {"question": "Какое число идёт после 9?", "answer": "10"},
    {"question": "Какое число идёт перед 1?", "answer": "0"},
    {"question": "Сколько лап у пчелы?", "answer": "6"},
    {"question": "Какой праздник отмечают 31 декабря?", "answer": "Новый год"},
    {"question": "Какой праздник отмечают 8 марта?", "answer": "Женский день"},
    {"question": "Какой праздник отмечают 9 мая в России?", "answer": "День Победы"},
    {"question": "Сколько дней в феврале?", "answer": "28"},
    {"question": "Сколько дней в високосном году?", "answer": "366"},
    {"question": "Какая валюта используется в России?", "answer": "Рубль"},
    {"question": "Какая валюта используется в США?", "answer": "Доллар"},
    {"question": "Какая валюта используется в Евросоюзе?", "answer": "Евро"},
    {"question": "Что нужно делать перед едой?", "answer": "Мыть руки"},
    {"question": "Сколько пальцев на одной руке у человека?", "answer": "5"},
    {"question": "Сколько колёс у велосипеда?", "answer": "2"},
    {"question": "Сколько хвостов у кошки?", "answer": "1"},
    {"question": "Какого цвета небо в ясный день?", "answer": "Голубое"},
    {"question": "Что делает солнце утром?", "answer": "Встаёт"},
    {"question": "Сколько сторон у квадрата?", "answer": "4"},
    {"question": "Какой фрукт жёлтый и длинный?", "answer": "Банан"},
    {"question": "Что делают ногами, чтобы ходить?", "answer": "Шагают"},
    {"question": "Какой напиток получают из молока?", "answer": "Кефир"},
    {"question": "Как зовут сказочного мальчика с длинным носом?", "answer": "Буратино"}
]

questions_liter = [
    {"question": "Кто написал роман Война и мир(только фамилия)?", "answer": "Толстой"},
    {"question": "Кто написал Евгения Онегина(только фамилия)?", "answer": "Пушкин"},
    {"question": "Кто написал Анну Каренин(только фамилия)у?", "answer": "Толстой"},
    {"question": "Кто написал сказку Руслан и Людмила(только фамилия)?", "answer": "Пушкин"},
    {"question": "Кто написал Маленького принца(только фамилия)?", "answer": "Сент-Экзюпери"},
    {"question": "Кто автор романа Преступление и наказание(только фамилия)?", "answer": "Достоевский"},
    {"question": "Кто написал Гарри Поттера(только фамилия)?", "answer": "Роулинг"},
    {"question": "Кто автор Ревизора(только фамилия)?", "answer": "Гоголь"},
    {"question": "Кто автор Мастера и Маргариты(только фамилия)?", "answer": "Булгаков"},
    {"question": "Кто написал Детей капитана Гранта?", "answer": "Жюль Верн"},
    {"question": "Кто написал Три мушкетёра?", "answer": "Александр Дюма"},
    {"question": "Кто автор Алых парусов?", "answer": "Александр Грин"},
    {"question": "Кто написал Сказку о рыбаке и рыбке(только фамилия)?", "answer": "Пушкин"},
    {"question": "Кто автор пьесы Гроза(только фамилия)?", "answer": "Островский"},
    {"question": "Кто автор Чайки(только фамилия)?", "answer": "Чехов"},
    {"question": "Как зовут главного героя романа Гарри Поттер?", "answer": "Гарри Поттер"},
    {"question": "Кто написал Шерлока Холмса(только фамилия)?", "answer": "Конан Дойл"},
    {"question": "Кто написал Путешествия Гулливера?", "answer": "Джонатан Свифт"},
    {"question": "Кто автор Двенадцати стульев(две персоны)?", "answer": "Илья и Петров"},
    {"question": "Кто написал Белоснежку и семь гномов?", "answer": "Братья Гримм"},
    {"question": "В каком городе родился ученый и филолог Махмуд Кашгари", "answer": "Кашгар"},
    {"question": "Кто написал роман Отцы и дети (только фамилия)?", "answer": "Тургенев"},
    {"question": "Кто написал пьесу Ревизор (только фамилия)?", "answer": "Гоголь"},
    {"question": "Кто автор поэмы Мцыри (только фамилия)?", "answer": "Лермонтов"},
    {"question": "Кто написал сказку Конёк-Горбунок (только фамилия)?", "answer": "Ершов"},
    {"question": "Кто написал роман Тихий Дон (только фамилия)?", "answer": "Шолохов"},
    {"question": "Кто написал пьесу Вишнёвый сад (только фамилия)?", "answer": "Чехов"},
    {"question": "Кто автор произведения Человек-невидимка?", "answer": "Герберт Уэллс"},
    {"question": "Кто написал роман Оливер Твист?", "answer": "Чарльз Диккенс"},
    {"question": "Кто автор книги Робинзон Крузо?", "answer": "Даниэль Дефо"},
    {"question": "Кто написал роман Дубровский (только фамилия)?", "answer": "Пушкин"}
]

questions_history = [
    {"question": "Какая страна родина Олимпийских игр?", "answer": "Греция"},
    {"question": "В каком году началась Великая Отечественная война?", "answer": "1941"},
    {"question": "В каком году она закончилась?", "answer": "1945"},
    {"question": "Кто был первым президентом США(только фамилия)?", "answer": "Вашингтон"},
    {"question": "Кто был первым человеком в космосе(только фамилия)?", "answer": "Гагарин"},
    {"question": "В каком году открыл Америку Колумб?", "answer": "1492"},
    {"question": "Как называли правителей Египта?", "answer": "Фараоны"},
    {"question": "Какой город был столицей Древнего Рима?", "answer": "Рим"},
    {"question": "В каком году произошла Октябрьская революция в России?", "answer": "1917"},
    {"question": "Кто был первым царём всея Руси(только прозвище)?", "answer": "Грозный"},
    {"question": "Кто был императором Франции(только имя)?", "answer": "Наполеон"},
    {"question": "Как звали жену Николая II(только имя)?", "answer": "Александра"},
    {"question": "В каком веке изобрели печатный станок(назвать век в цифрах)?", "answer": "15"},
    {"question": "Кто написал Декларацию независимости США(только фамилию)?", "answer": "Джефферсон"},
    {"question": "Какой город был разрушен извержением Везувия?", "answer": "Помпеи"},
    {"question": "Кто был первым президентом России(только фамилия)?", "answer": "Ельцин"},
    {"question": "Какой народ построил пирамиды?", "answer": "Египтяне"},
    {"question": "В каком году человек впервые ступил на Луну?", "answer": "1969"},
    {"question": "Кто руководил Советским Союзом во время Второй мировой войны(только фамилия)?", "answer": "Сталин"},
    {"question": "Как называли воинов в Древней Японии?", "answer": "Самураи"},
    {"question": "В каком городе началась Первая мировая война?", "answer": "Сараево"},
    {"question": "Кто был первым императором Рима?", "answer": "Октавиан Август"},
    {"question": "Когда началась Первая мировая война?", "answer": "1914"},
    {"question": "Когда закончилась Первая мировая война?", "answer": "1918"},
    {"question": "Как назывался древний город, стоявший на реке Тигр?", "answer": "Вавилон"},
    {"question": "Кто был королевой Англии во время Второй мировой войны?", "answer": "Елизавета 2"},
    {"question": "Кто был основателем Монгольской империи?", "answer": "Чингисхан"},
    {"question": "В каком году распался СССР?", "answer": "1991"},
    {"question": "Как назывался корабль Колумба?", "answer": "Санта-Мария"},
    {"question": "Кто был лидером революции на Кубе?", "answer": "Фидель Кастро"},
    {"question": "Как называлась древняя страна на берегах Нила?", "answer": "Египет"}
]

questions_geography = [
    {"question": "Какой континент самый большой по площади?", "answer": "Азия"},
    {"question": "Как называется столица Франции?", "answer": "Париж"},
    {"question": "Сколько континентов на Земле?", "answer": "7"},
    {"question": "Какая столица России?", "answer": "Москва"},
    {"question": "Какая столица Великобритании?", "answer": "Лондон"},
    {"question": "Какая столица Германии?", "answer": "Берлин"},
    {"question": "Какая столица Италии?", "answer": "Рим"},
    {"question": "Какая столица Испании?", "answer": "Мадрид"},
    {"question": "Какая столица Канады?", "answer": "Оттава"},
    {"question": "Какая столица США?", "answer": "Вашингтон"},
    {"question": "Какая самая длинная река в мире?", "answer": "Нил"},
    {"question": "Какое самое большое море?", "answer": "Филиппинское"},
    {"question": "Какое самое высокое озеро в мире?", "answer": "Титикака"},
    {"question": "Какая самая высокая гора?", "answer": "Эверест"},
    {"question": "Сколько океанов на Земле?", "answer": "5"},
    {"question": "На каком континенте находится Египет?", "answer": "Африка"},
    {"question": "На каком континенте находится Бразилия?", "answer": "Южная Америка"},
    {"question": "Какой океан омывает Россию с востока?", "answer": "Тихий"},
    {"question": "Какой самый холодный континент?", "answer": "Антарктида"},
    {"question": "Какая страна известна как «страна восходящего солнца»?", "answer": "Япония"},
    {"question": "Сколько океанов на Земле", "answer": "4"},
    {"question": "Какая столица Китая?", "answer": "Пекин"},
    {"question": "Какая столица Японии?", "answer": "Токио"},
    {"question": "Какая столица Индии?", "answer": "Нью-Дели"},
    {"question": "Какая столица Бразилии?", "answer": "Бразилиа"},
    {"question": "Какая самая высокая гора в Африке?", "answer": "Килиманджаро"},
    {"question": "Какая пустыня самая большая в мире?", "answer": "Сахара"},
    {"question": "Какое самое большое озеро в мире?", "answer": "Каспийское"},
    {"question": "Какая река протекает через Каир?", "answer": "Нил"},
    {"question": "На каком материке находится Австралия?", "answer": "Австралия"},
    {"question": "Какой океан самый большой?", "answer": "Тихий"}
]


questions_cosmos = [
    {"question": "Кто был первым человеком на Луне?", "answer": "Нил Армстронг"},
    {"question": "Какая планета ближе всего к Солнцу?", "answer": "Меркурий"},
    {"question": "Какая планета известна как «Красная планета»?", "answer": "Марс"},
    {"question": "Как называется наша звезда?", "answer": "Солнце"},
    {"question": "Какая самая большая планета в Солнечной системе?", "answer": "Юпитер"},
    {"question": "Какая планета окружена кольцами?", "answer": "Сатурн"},
    {"question": "Сколько планет в Солнечной системе?", "answer": "8"},
    {"question": "Что изучает астрономия?", "answer": "Космос и небесные тела"},
    {"question": "Как называется галактика, в которой находится Земля?", "answer": "Млечный Путь"},
    {"question": "Как называются падающие звёзды?", "answer": "Метеоры"},
    {"question": "Как называются небесные тела, вращающиеся вокруг Солнца?", "answer": "Планеты"},
    {"question": "Как называется спутник, запущенный в 1957 году?", "answer": "Спутник-1"},
    {"question": "Как зовут первую собаку, побывавшую в космосе?", "answer": "Лайка"},
    {"question": "Как называется планета, самая дальняя от Солнца?", "answer": "Нептун"},
    {"question": "Что удерживает планеты на орбите вокруг Солнца?", "answer": "Гравитация"},
    {"question": "Как называется центр Солнечной системы?", "answer": "Солнце"},
    {"question": "Как называется объект, из которого ничего не может вырваться?", "answer": "Чёрная дыра"},
    {"question": "Кто был первым человеком в космосе?", "answer": "Юрий Гагарин"},
    {"question": "Как называется естественный спутник Земли?", "answer": "Луна"},
    {"question": "Как называется планета, известная своими сильными ветрами?", "answer": "Нептун"},
    {"question": "Возможно ли выжить человеку попав в черную дыру?", "answer": "Нет"},
    {"question": "Какая планета ближе всего к Земле?", "answer": "Венера"},
    {"question": "Какая планета имеет самый длинный день?", "answer": "Венера"},
    {"question": "Какая планета вращается в обратную сторону?", "answer": "Венера"},
    {"question": "Как называется четвёртая планета от Солнца?", "answer": "Марс"},
    {"question": "Какая планета самая маленькая в Солнечной системе?", "answer": "Меркурий"},
    {"question": "Какой спутник Юпитера самый большой?", "answer": "Ганимед"},
    {"question": "Как называется путь, по которому планета движется вокруг Солнца?", "answer": "Орбита"},
    {"question": "Как называется яркий хвостатый объект, пролетающий мимо Солнца?", "answer": "Комета"},
    {"question": "Как называется сила, удерживающая Луну вокруг Земли?", "answer": "Гравитация"},
    {"question": "Что находится в центре галактики Млечный Путь?", "answer": "Чёрная дыра"}
]

questions_anime = [
    {"question": "Как зовут главного героя аниме Наруто?", "answer": "Наруто"},
    {"question": "Как зовут главного героя One Piece?", "answer": "Луффи"},
    {"question": "Как зовут покемона, который говорит «Пикачу»?", "answer": "Пикачу"},
    {"question": "В каком аниме есть персонаж по имени Гоку?", "answer": "Драгон Болл"},
    {"question": "Как зовут главного героя Death Note?", "answer": "Лайт Ягами"},
    {"question": "Как зовут бога смерти из Death Note?", "answer": "Рюк"},
    {"question": "Как зовут девушку из Сейлор Мун?", "answer": "Усаги Цукино"},
    {"question": "В каком аниме есть Титан-убийца?", "answer": "Атака титанов"},
    {"question": "Как зовут главного героя Блич?", "answer": "Ичиго Куросаки"},
    {"question": "Как зовут главного героя Моя геройская академия?", "answer": "Изуку Мидория"},
    {"question": "Как зовут главного героя Токийский гуль?", "answer": "Канэки Кен"},
    {"question": "Как зовут учителя из Класс убийц?", "answer": "Коро-сэнсэй"},
    {"question": "Как зовут главного героя Демон-слейера?", "answer": "Тандзиро Камадо"},
    {"question": "Как зовут ведьмочку из Мой сосед Тоторо?", "answer": "Мэй"},
    {"question": "Кто создал студию Ghibli?", "answer": "Хаяо Миядзаки"},
    {"question": "В каком аниме есть персонаж Леви?", "answer": "Атака титанов"},
    {"question": "Как зовут главного героя Боруто?", "answer": "Боруто Удзумаки"},
    {"question": "Как зовут детектива из Death Note?", "answer": "Эл"},
    {"question": "Как зовут героя, который ищет философский камень?", "answer": "Эдвард Элрик"},
    {"question": "Как зовут главного героя аниме Naruto Shippuden во взрослом возрасте?", "answer": "Наруто"},
    {"question": "Как зовут главную героиню аниме Sword Art Online?", "answer": "Асуна Юки"},
    {"question": "Как зовут главного героя аниме One Punch Man?", "answer": "Сайтама"},
    {"question": "Как зовут главную героиню аниме Ведьмина служба доставки?", "answer": "Кики"},
    {"question": "Как зовут главного героя аниме Hunter x Hunter?", "answer": "Гон Фрикс"},
    {"question": "Как зовут главного героя Fairy Tail?", "answer": "Нацу Драгнил"},
    {"question": "Как зовут главную героиню аниме Человек-бензопила?", "answer": "Пауэр"},
    {"question": "Как зовут главного героя аниме Ванпанчмен?", "answer": "Сайтама"},
    {"question": "Как зовут главного героя аниме Самурай Чамплу?", "answer": "Муген"},
    {"question": "Как зовут главного героя аниме Ковбой Бибоп?", "answer": "Спайк Шпигель"},
    {"question": "Как зовут главную героиню аниме Ведьмина служба доставки?", "answer": "Кики"},
    {"question": "Как зовут главного героя аниме Re:Zero?", "answer": "Субару Нацуки"}
]

index_voprosa = 0
kolvo_prav_otvet = 0
questions = []
game_start_afterstart = False
started_napisano = False

@dp.message(Command("start"))
async def start(message: types.Message):
    global started_napisano
    started_napisano = True
    await message.answer(
        """Привет, я твой телеграм-бот - игра викторина!
        По каким темам ты хочешь вести викторину:
        /liter - литература
        /history - история
        /geography - география
        /cosmos - космос
        /default_game - простые вопросы
        /anime - вопросы по аниме""")

@dp.message(Command("stop"))
async def stop_midgame(message: types.Message):
    global game_start_afterstart, index_voprosa, kolvo_prav_otvet, questions
    if game_start_afterstart:
        game_start_afterstart = False
        await message.answer(
            f"""Вы остановили игру. Ваш результат: {kolvo_prav_otvet}/{index_voprosa}
            Если хотите начать заново, напишите /start.""")
    else:
        await message.answer("Игра ещё не запущена. Напишите /start, чтобы начать.")

@dp.message(Command("liter"))
async def liter(message: types.Message):
    await start_game(message, questions_liter, "Игра - викторина по литературе начинается! если хочешь завершить игру, напиши /stop")

@dp.message(Command("history"))
async def history(message: types.Message):
    await start_game(message, questions_history, "Игра - викторина по истории начинается! если хочешь завершить игру, напиши /stop")

@dp.message(Command("geography"))
async def geography(message: types.Message):
    await start_game(message, questions_geography, "Игра - викторина по географии начинается! если хочешь завершить игру, напиши /stop")

@dp.message(Command("cosmos"))
async def cosmos(message: types.Message):
    await start_game(message, questions_cosmos, "Игра - викторина по космосу начинается! если хочешь завершить игру, напиши /stop")

@dp.message(Command("default_game"))
async def default_game(message: types.Message):
    await start_game(message, questions_default_game, "Игра - викторина по простым вопросам начинается! если хочешь завершить игру, напиши /stop")

@dp.message(Command("anime"))
async def anime(message: types.Message):
    await start_game(message, questions_anime, "Игра - викторина по аниме начинается! если хочешь завершить игру, напиши /stop")

async def send_question(message: types.Message):
    global index_voprosa, game_start_afterstart, kolvo_prav_otvet
    if index_voprosa < len(questions):
        await message.answer(f"Вопрос {index_voprosa + 1}: {questions[index_voprosa]['question']}")
    else:
        await message.answer(f"Ты прошел викторину, правильных ответов: {kolvo_prav_otvet}/{index_voprosa}")
        game_start_afterstart = False

async def answer_question(message: types.Message):
    global kolvo_prav_otvet, index_voprosa, game_start_afterstart
    if message.text.startswith("/"):
        await message.answer("Можно только ответить на вопрос, нельзя команды")
        return
    if index_voprosa >= len(questions):
        await message.answer(f"Викторина закончена, правильных ответов: {kolvo_prav_otvet}/{index_voprosa}")
        game_start_afterstart = False
        return
    user_answer = message.text.strip().lower()
    correct_answer = questions[index_voprosa]["answer"].lower().strip()
    if user_answer == correct_answer:
        await message.answer("Правильно, теперь следующий вопрос")
        kolvo_prav_otvet += 1
    else:
        await message.answer(f"Неправильно, правильный ответ: {questions[index_voprosa]['answer']}, следующий вопрос: ")
    index_voprosa += 1
    await send_question(message)

@dp.message()
async def handle_answer(message: types.Message):
    global game_start_afterstart, started_napisano
    if not started_napisano:
        if not message.text.startswith("/start"):
            await message.answer("Напишите /start, чтобы начать игру - викторину")
        return
    if not game_start_afterstart:
        if message.text.startswith("/"):
            await message.answer("Неизвестная команда, выберите жанр сверху чтобы начать")
        else:
            await message.answer("""Вы можете выбирать только жанры:
                /liter - литература
                /history - история
                /geography - география
                /cosmos - космос
                /default_game - простые вопросы
                /anime - вопросы по аниме""")
        return
    await answer_question(message)

async def start_game(message: types.Message, tema_voprosov, text):
    global index_voprosa, kolvo_prav_otvet, questions, game_start_afterstart
    if game_start_afterstart:
        await message.answer("Игра уже идет, нельзя писать команды, напишите ответ, но если хотите завершить игру напишите /stop")
        return
    questions = tema_voprosov.copy()
    random.shuffle(questions)
    index_voprosa = 0
    kolvo_prav_otvet = 0
    game_start_afterstart = True
    await message.answer(text)
    await send_question(message)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())

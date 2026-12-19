from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram import F, Router
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from src.keyboards import keyboard_main, inline, inline_again
from db.users import create_user, get_user, update_user, delete_user
from db.results import get_score, save_results
from db.questions import get_all_questions

router = Router()


class Quiz(StatesGroup):
    waiting_answer = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    user = create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.full_name
    )
    await message.answer(
        f"Привет. {message.from_user.full_name}!\nЯ твой бот. Вот такой ответ от БД: {user}",
        reply_markup=keyboard_main
    
    )
    print(f"Написал пользователь {message.from_user.first_name}, его ID: {message.from_user.id}, его ник: {message.from_user.username}")
          
@router.message(Command('me'))
async def cmd_me(message: Message):
    user = get_user(message.from_user.id)

    if user:
        await message.answer(
            f"Твой профиль:\n"
            f"ID: {user['id']}\n"
            f"Telegram ID: {user['telegram_id']}\n"
            f"Имя: {user['username']}"
        )
    else:
        await message.answer("Пользователь не найден")


@router.message(Command('rename'))
async def cmd_rename(message: Message):
    new_username = message.text.split(maxsplit=1)

    if len(new_username) < 2:
        await message.answer("Напиши новое имя: /rename Aizirek")
    else:
        user = update_user(
            message.from_user.id,
            new_username[1]
        )

        if user:
            await message.answer("Имя успешно изменено!")
        else:
            await message.answer("Пользователь не найден")


@router.message(Command('delete_me'))
async def cmd_delete_me(message: Message):
    user = get_user(message.from_user.id)

    if user:
        delete_user(message.from_user.id)
        await message.answer("Твой профиль удалён из базы данных.")
    else:
        await message.answer("Пользователь не найден")


@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer(
        '/start - регистрация\n'
        '/help - список команд\n'
        '/me - посмотреть профиль\n'
        '/rename - изменить имя\n'
        '/delete_me - удалить профиль',
        reply_markup=inline,
    )


@router.message(Command('score'))
async def cmd_score(message: Message):
    user = get_user(telegram_id= message.from_user.id)
    if not user:
        await message.answer("Сначала напиши команду .start")
    data = get_score(user_id=user["id"])
    await message.answer(f"Твой счет: {data["correct"]}/{data["total"]}")

@router.message(F.text.lower()=='пока')
async def cmd_bye(message: Message):
    await message.answer(
        "пока👋🏻"
    )
@router.message(Command('about'))
async def cmd_about(message: Message):
    await message.answer(
        "Я Optimus Prime! Меня создала Айзирек."
    )

# @router.message(Command('docs'))
# async def cmd_docs(message:Message):
#     await message.answer("Choose language",
#         reply_markup=inline,
#     )

@router.message(F.text =='Каталог')
async def cmd_catalog(message: Message):
    await message.answer("Наш каталог к сожалению пустой")




# FSM
# Старт викторины по инлайн кнопке

@router.callback_query(F.data == 'quiz_start')
async def quiz_start(callback: CallbackQuery, state:FSMContext):
    await callback.answer("Начинаем игру!", show_alert=True)
    questions = get_all_questions()            #тянем из БД

    if not questions:
        await callback.message.answer("Вопросов нет")
        return
    
    await state.update_data(index=0, score=0, questions=questions) # сохраняю прогресс 
    await state.set_state(Quiz.waiting_answer) # присвоение состояния
    await callback.message.answer(f"Вопрос 1: {questions[0] ["question_text"]}")



@router.message(Quiz.waiting_answer)
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data['score']
    questions = data["questions"]
    user = get_user(telegram_id=message.from_user.id)
    q = questions[index]



    is_correct = message.text.lower() == q["correct_answer"]
    save_results(
        user_id=user["id"],
        question_id=q['id'],
        is_correct=is_correct
    )

    if is_correct:
        score += 1
        await message.answer('Правильно! +1')
    else:
        await  message.answer(f"Неверно. Правильный ответ: {q["correct_answer"]}")


    index += 1
    if index >= len(questions):
        await message.answer(f"Конец! Счет: {score}/{len(questions)}")
        await state.clear()
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index +1}: {questions[index]["question_text"]}")




# @router.callback_query(F.data == 'quiz_start')
# async def quiz_start(callback: CallbackQuery, state: FSMContext):
#     await callback.answer("Начинаем игру!", show_alert=True)
#     await state.update_data(index=0, score=0)  # сохраняю прогресс
#     await state.set_state(Quiz.waiting_answer)  # присвоение состояния
#     await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")


# @router.message(Quiz.waiting_answer)
# async def handle_message(message: Message, state: FSMContext):
#     data = await state.get_data()
#     index = data["index"]
#     score = data['score']

#     if message.text.lower() == QUESTIONS[index]['a'].lower():
#         score += 1
#         await message.answer('Правильно! +1')
#     else:
#         await message.answer(
#             f"Неверно. Правильный ответ: {QUESTIONS[index]['a']}")

#     index += 1
#     if index >= len(QUESTIONS):
#         await message.answer(f"Счет: {score}/{len(QUESTIONS)}",
#             reply_markup=inline_again)
#         await state.clear()

#     else:
#         await state.update_data(index=index, score=score)
#         await message.answer(f"Вопрос {index + 1}: {QUESTIONS[index]['q']}")


# @router.callback_query(F.data == 'play_again')
# async def play_again(callback: CallbackQuery, state: FSMContext):
#     await callback.answer("Начинаем заново!")

#     await state.update_data(index=0, score=0)
#     await state.set_state(Quiz.waiting_answer)

#     await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")




# @router.message(F.text == 'Python')
# async def info_python(message: Message):
#     await message.answer("Python — это высокоуровневый язык программирования общего назначения. Он был создан Гвидо ван Россумом и выпущен в 1991 году.")

# @router.message(F.text == 'Java')
# async def info_java(message: Message):
#     await message.answer("Java — это популярный высокоуровневый язык программирования, созданный Джеймсом Гослингом (James Gosling) в компании Sun Microsystems. Он был официально выпущен в 1995 году. Сегодня Java широко используется в разработке программного обеспечения благодаря своей надёжности, безопасности и возможности работать на разных операционных системах.")

# @router.message(F.text =='JavaScript')
# async def info_javascriptz(message: Message):
#     await message.answer("JavaScript — это популярный высокоуровневый язык программирования, созданный Бренданом Айком (Brendan Eich) в 1995 году. JavaScript позволяет создавать динамические и интерактивные веб-сайты")

@router.message()
async def echo(message: Message):
    await message.answer(f"Ты написал: {message.text}")

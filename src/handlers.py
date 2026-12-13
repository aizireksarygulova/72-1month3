from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram import F, Router
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from src.keyboards import keyboard_main, inline, inline_again
from src.questions import QUESTIONS

router = Router()


class Quiz(StatesGroup):
    waiting_answer = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет. {message.from_user.full_name}\n",
        reply_markup=keyboard_main
    
    )
    print(f"Написал пользователь {message.from_user.first_name}, его ID: {message.from_user.id}, его ник: {message.from_user.username}")
          

@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer(
        '/start - приветствие\n'
        '/help - список команд',
        reply_markup=inline,
    )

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




#FSM
#Старт викторины по инлайн кнопке

# @router.callback_query(F.data == 'quiz_start')
# async def quiz_start(callback: CallbackQuery, state:FSMContext):
#     await callback.answer("Начинаем игру!", show_alert=True)
#     await state.update_data(index=0, score=0,) # сохраняю прогресс 
#     await state.set_state(Quiz.waiting_answer) # присвоение состояния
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
#         await  message.answer(f"Неверно. Правильный ответ: {QUESTIONS[index]['a']}")


#     index += 1
#     if index >= len(QUESTIONS):
#         await message.answer(f"Конец! Счет: {score}/{len(QUESTIONS)}")
#         await state.clear()
#     else:
#         await state.update_data(index=index, score=score)
#         await message.answer(f"Вопрос {index +1}: {QUESTIONS[index]['q']}")




@router.callback_query(F.data == 'quiz_start')
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!", show_alert=True)
    await state.update_data(index=0, score=0)  # сохраняю прогресс
    await state.set_state(Quiz.waiting_answer)  # присвоение состояния
    await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")


@router.message(Quiz.waiting_answer)
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data['score']

    if message.text.lower() == QUESTIONS[index]['a'].lower():
        score += 1
        await message.answer('Правильно! +1')
    else:
        await message.answer(
            f"Неверно. Правильный ответ: {QUESTIONS[index]['a']}")

    index += 1
    if index >= len(QUESTIONS):
        await message.answer(f"Счет: {score}/{len(QUESTIONS)}",
            reply_markup=inline_again)
        await state.clear()

    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {QUESTIONS[index]['q']}")


@router.callback_query(F.data == 'play_again')
async def play_again(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем заново!")

    await state.update_data(index=0, score=0)
    await state.set_state(Quiz.waiting_answer)

    await callback.message.answer(f"Вопрос 1: {QUESTIONS[0]['q']}")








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

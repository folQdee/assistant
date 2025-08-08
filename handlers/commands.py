from aiogram import Router, types
from aiogram.filters import Command

from ai import agent    
from db.storage import add_task_db, get_tasks, delete_task

router = Router()

@router.message(Command("add"))
async def add_task(message: types.Message):
    task_text = message.text.replace("/add", "").strip()
    if not task_text:
        await message.answer("Пожалуйста, укажи текст задачи после команды /add.")
        return

    await message.answer("Анализирую задачу...")

    # Получаем приоритет через LLM
    priority = agent.get_priority(task_text)

    add_task_db(message.from_user.id, task_text, priority)
    await message.answer(f"Задача добавлена с приоритетом: {priority}")


@router.message(Command("delete"))
async def delete_task_cmd(message: types.Message):
    user_id = message.from_user.id
    try:
        index = int(message.text[8:].strip()) - 1
        tasks = get_tasks(user_id)
        if 0 <= index < len(tasks):
            task_id = tasks[index][0]
            delete_task(task_id)
            await message.answer("Задача удалена 🗑️")
        else:
            await message.answer("Неверный номер задачи")
    except (ValueError, IndexError):
        await message.answer("Используй: /delete 2 — чтобы удалить 2-ю задачу")


@router.message(Command("analyze"))
async def analyze_tasks(message: types.Message):
    user_id = message.from_user.id
    tasks = get_tasks(user_id)
    text = "\n".join(
        [f"Задача:{task}\nПриоритет:{priority}\n" for _, task, priority in tasks]
    )

    analysis = agent.get_analysis(text)
    await message.answer(analysis)
    
    

@router.message(Command("list"))
async def view_tasks(message: types.Message):
    user_id = message.from_user.id
    tasks = get_tasks(user_id)

    if not tasks:
        await message.answer("У тебя пока нет задач 📭")
        return

    formatted = "\n".join([f"{i+1}. {task[1]}" for i, task in enumerate(tasks)])
    await message.answer(f"Твои задачи:\n{formatted}")



@router.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Вот тут должен быть ответ")

@router.message(Command("help"))
async def help_handler(message: types.Message):
    await message.answer("Ответ для help")

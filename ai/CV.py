from aiogram import Bot, Dispatcher, types, Router, F
from aiogram.types import FSInputFile
from aiogram.types import Message
from aiogram.types import InputFile
from dotenv import load_dotenv
from ultralytics import YOLO
import cv2
import os


router = Router()

model = YOLO("yolov8n.pt") 

from pathlib import Path


@router.message(F.photo)
async def photo_classifier(message: Message):
    os.makedirs("images", exist_ok=True)

    file_id = message.photo[-1].file_id
    file = await message.bot.get_file(file_id)
    file_path = file.file_path

    image_path = "images/input.jpg"
    await message.bot.download_file(file_path, image_path)

    results = model.predict(image_path, save=True)

    output_image_path = Path(results[0].save_dir) / "input.jpg"
    photo = FSInputFile(output_image_path)

    await message.bot.send_photo(chat_id=message.chat.id, photo=photo)




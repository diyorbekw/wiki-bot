from aiogram import Bot, Dispatcher
from data import config
from baza.postgresql import Database

ADMINS = config.ADMINS
TOKEN = config.BOT_TOKEN
CHANNELS = config.CHANNELS

bot = Bot(TOKEN)
db = Database()
dp = Dispatcher()
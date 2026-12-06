import time
import yaml
from llmfeed.feed import Feed
from llmfeed.llm import Bot
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(),
    ]
)

logger = logging.getLogger(__name__)

feed = Feed()

with open("bots.yaml", "r", encoding="utf-8") as file:
    bots_data = yaml.safe_load(file)
bots = []
for bot in bots_data.get("agents", []):
    name = bot.get("name")
    description = bot.get("description")
    api_key = bot.get("api_key")
    base_url = bot.get("base_url")
    model_name = bot.get("model_name")

    if name and description and api_key and base_url and model_name:
        bot = Bot(feed=feed, name=name, personality=description, api_key=api_key, base_url=base_url, model_name=model_name)
        logger.info(f"Initialized bot: {name}")
        bots.append(bot)

while 1:
    now = datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    print(f"Current time: {formatted_time}")
    for bot in bots:
        bot.act(time=formatted_time)
    time.sleep(30)

import time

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
bob = Bot(feed=feed, name="Bob", personality="Just normal Bob")
alice = Bot(feed=feed, name="Alice", personality="Just normal Alice")
justin = Bot(feed=feed, name="Justin", personality="Just normal Justin")


while 1:
    now = datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    print(f"Current time: {formatted_time}")
    bob.act(time=formatted_time)
    alice.act(time=formatted_time)
    justin.act(time=formatted_time)
    time.sleep(30)

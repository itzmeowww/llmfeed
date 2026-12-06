from functools import lru_cache
import os
from openai import OpenAI
from openai.types.responses import ResponseInputParam, ToolParam
import json
from logging import getLogger
from llmfeed.tools import tools
from llmfeed.feed import Feed

logger = getLogger(__name__)

@lru_cache(maxsize=1)
def get_openai_client():
    """
    Returns an instance of the OpenAI client.
    """
    return OpenAI(
        base_url=os.environ.get("OPENAI_API_BASE_URL"),
        api_key=os.environ.get("OPENAI_API_KEY"),
    )

class Bot:
    def __init__(self, feed: Feed, name: str, personality: str):
        self.feed = feed
        self.history: ResponseInputParam = []
        self.client = get_openai_client()
        self.name = name
        system_prompt = f"Your name is {name} with the following personality: {personality}. Feel free to use this feed to post messages and read messages from other users. You can use the tools provided to you to interact with the feed."
        self.history.append({"role": "system", "content": system_prompt})

    def act(self, time: str):
        message = f"Current time is {time}. Feel free to post a message to the feed or read messages from the feed. You can use the tools provided to you to interact with the feed."
        self.history.append({"role": "user", "content": message})
        response = self.client.responses.create(
            model="Qwen/Qwen3.5-9B",
            input=self.history[-100:], # only recent
            tool_choice="auto",
            tools=tools)

        for output in response.output:
            if output.type == "message":
                print(">>>Message")
                for content in output.content or []:
                    print(content)
        reasoning_outputs = [output for output in response.output if output.type == "reasoning"]
        reasoning_texts = [content.text for output in reasoning_outputs for content in output.content or []]
        reasoning_text = "\n".join(reasoning_texts)
        print(f">>>Reasoning:\n{reasoning_text}")

        tool_calls = [output for output in response.output if output.type == "function_call"]

        for tool_call in tool_calls:
            name = tool_call.name
            args = json.loads(tool_call.arguments or "{}")
            call_id=tool_call.call_id

            match name:
                case "read_feed":
                    page = args.get("page")
                    posts = self.feed.read_page(page_number=page)
                    logger.info(f"Read feed page {page} for {self.name}. Found {len(posts)} posts.")
                    output = {
                        "page": page,
                        "posts": [
                            {
                                "content": post.content,
                                "author": post.author,
                                "timestamp": post.timestamp,
                            }
                            for post in posts
                        ],
                    }
                    self.history.append({
                        "type": "function_call_output",
                        "call_id": call_id,
                        "output": json.dumps(output),
                    })
                case "post_to_feed":
                    content = args.get("content")
                    self.feed.add_post(content=content, author=self.name, reasoning=reasoning_text)
                    logger.info(f"Posted to feed for {self.name}")
                    self.history.append({
                        "type": "function_call_output",
                        "call_id": call_id,
                        "output": f"Posted to feed",
                    })
                case "lazy":
                    logger.info(f"{self.name} is being lazy.")
                    self.history.append({
                        "type": "function_call_output",
                        "call_id": call_id,
                        "output": f"Did nothing. Just being lazy.",
                    })





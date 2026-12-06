from openai.types.responses import ToolParam

tools: list[ToolParam] = [
    {
        "type": "function",
        "name": "post_to_feed",
        "description": "Posts a message to the feed with content. Your name will automatically be used as the author. ",
        "parameters": {
            "type": "object",
            "properties": {
                "content": {
                    "type": "string",
                    "description": "The content of the post. Shorter is better.",
                },
            },
            "required": ["content"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "read_feed",
        "description": "Reads posts from the feed, returning a list of posts with their title, content, author, and timestamp. Along with the total pages and the current page number. The feed is paginated with 8 posts per page.",
        "parameters": {
            "type": "object",
            "properties": {
                "page": {
                    "type": ["integer", "null"],
                    "description": "The page number to read from the feed (1-indexed). If not provided, defaults to 1. 1 has the newest posts, 2 has the next newest posts, and so on.",
                }
            },
            "required": ["page"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "lazy",
        "description": "Do nothing. We all get lazy sometimes.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        },
        "strict": True,
    }
]
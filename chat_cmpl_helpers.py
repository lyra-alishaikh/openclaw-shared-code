from typing import List, Dict, Optional

class ChatCmplHelpers:
    """
    Helper methods for managing chat completion messages and contexts.
    """
    @staticmethod
    def construct_prompt(messages: List[Dict[str, str]], system_prompt: Optional[str] = None) -> List[Dict[str, str]]:
        """
        Ensures the message sequence is correctly structured for an LLM call.
        """
        if system_prompt:
            return [{"role": "system", "content": system_prompt}] + messages
        return messages

    @staticmethod
    def extract_last_message(response: Dict) -> str:
        """
        Parses the raw API response to retrieve the assistant's content.
        """
        try:
            return response["choices"][0]["message"]["content"]
        except (KeyError, IndexError):
            return "Error: Could not parse response."

    @staticmethod
    def limit_context(messages: List[Dict[str, str]], max_tokens: int = 4000) -> List[Dict[str, str]]:
        """
        Truncates the message history to fit within a token limit.
        """
        # This is a simplified token count (character based) for illustration
        current_len = 0
        limited_msgs = []
        for msg in reversed(messages):
            msg_len = len(msg["content"])
            if current_len + msg_len > max_tokens:
                break
            limited_msgs.insert(0, msg)
            current_len += msg_len
        return limited_msgs

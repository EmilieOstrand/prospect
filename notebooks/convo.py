import os
from openai import AzureOpenAI

CLIENT = AzureOpenAI(
            azure_endpoint="https://mtha-testbed-proj-resource.azure-api.net/kiosk", 
            api_key=os.getenv("AZURE_OPENAI_API_KEY_1"),
            api_version="2024-02-01"
        )

def ask(model: str, prompt: str, system: str = None) -> str:
    """
    Send a message and return the reply.
    This is a stateless function, it does not maintain conversation history.
    """
    messages = [{'role': 'system', 'content': system or 'You are a helpful assistant.'},
                {'role': 'user', 'content': prompt}]
    params = {'model': model, 'messages': messages}
    response = CLIENT.chat.completions.create(**params)
    content = response.choices[0].message.content
    return content


class Convo:
    """
    A stateful conversation with a single LLM,
    using the OpenAI-compatible chat interface.
    """

    def __init__(self, model: str, system: str = None) -> None:
        self.model = model
        self.system = system
        self.messages = [{'role': 'system', 'content': self.system or 'You are a helpful assistant.'}]
        self.log_data = []
        self._client = CLIENT
        return
    
    def __repr__(self) -> str:
        return f"<Convo model={self.model}, system={self.system}, messages={len(self.messages) - 1}>"

    def ask(self, prompt: str) -> str:
        """
        Send a message and return the reply.
        Appends both to conversation history.
        """
        self.messages.append({'role': 'user', 'content': prompt})
        params = {'model': self.model, 'messages': self.messages}
        response = self._client.chat.completions.create(**params)
        content = response.choices[0].message.content
        self.messages.append({'role': 'assistant', 'content': content})
        self.log_data.append(response)
        return content
    
    def history(self) -> list:
        """
        Get the message history of the current Convo.
        This only includes the text of the messages.
        Use log() to get the full response objects.
        """
        return self.messages

    def log(self) -> list:
        """
        Get the log of the current Convo.
        The full response objects are stored in the log.
        """
        return self.log_data

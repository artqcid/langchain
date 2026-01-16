"""
llama_client_kiff.py

HTTP Client für llama.cpp Server auf localhost:8080
- LangChain-kompatibel
- Unterstützt Completion Endpoint
"""

import requests
import json
from typing import List, Optional, Any
from pydantic import BaseModel, Field, ConfigDict
from langchain_core.language_models.base import BaseLanguageModel
from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from langchain_core.outputs.llm_result import LLMResult, Generation
from langchain_core.messages import BaseMessage, AIMessage


class LlamaClientKiff(BaseLanguageModel):
    """LangChain LLM Wrapper für llama.cpp Server"""
    
    model_config = ConfigDict(arbitrary_types_allowed=True)

    base_url: str = "http://localhost:8080"
    temperature: float = 0.1
    top_p: float = 0.9
    top_k: int = 40
    max_tokens: int = 512
    timeout: int = 60

    @property
    def _llm_type(self) -> str:
        return "llama_cpp_kiff"

    def invoke(
        self,
        input: Any,
        config: Optional[Any] = None,
        **kwargs: Any,
    ) -> BaseMessage:
        """Invoke the LLM with messages"""
        messages = input if isinstance(input, list) else [input]
        result = self._generate(messages, **kwargs)
        if result.generations:
            return AIMessage(content=result.generations[0][0].text)
        return AIMessage(content="")

    def generate_prompt(
        self,
        prompts: List[Any],
        stop: Optional[List[str]] = None,
        **kwargs: Any,
    ) -> LLMResult:
        """Generate prompt - for compatibility"""
        messages = [{"type": "text", "content": p} for p in prompts]
        return self._generate(messages, stop=stop, **kwargs)

    async def agenerate_prompt(
        self,
        prompts: List[Any],
        stop: Optional[List[str]] = None,
        **kwargs: Any,
    ) -> LLMResult:
        """Async generate prompt - for compatibility"""
        return self.generate_prompt(prompts, stop=stop, **kwargs)

    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs: Any,
    ) -> LLMResult:
        """
        Ruft llama.cpp Completion Endpoint auf

        Args:
            messages: Messages
            stop: Stop sequences
            **kwargs: Weitere Parameter

        Returns:
            LLMResult
        """
        try:
            # Convert messages to prompt string
            prompt = ""
            for msg in messages:
                if isinstance(msg, dict):
                    prompt += f"{msg.get('type', 'text')}: {msg.get('content', '')}\n"
                else:
                    prompt += f"{msg.type}: {msg.content}\n"

            # Payload für /completion Endpoint
            payload = {
                "prompt": prompt,
                "temperature": self.temperature,
                "top_p": self.top_p,
                "top_k": self.top_k,
                "n_predict": self.max_tokens,
                "stream": False,
            }

            if stop:
                payload["stop"] = stop

            # POST zu llama.cpp
            response = requests.post(
                f"{self.base_url}/completion",
                json=payload,
                timeout=self.timeout,
            )

            if response.status_code == 200:
                result = response.json()
                content = result.get("content", "")
                
                return LLMResult(
                    generations=[[Generation(text=content)]],
                    llm_output={"model": self._llm_type},
                )
            else:
                raise Exception(
                    f"llama.cpp returned status {response.status_code}: {response.text}"
                )

        except requests.exceptions.ConnectionError:
            raise Exception(
                f"Cannot connect to llama.cpp server at {self.base_url}. Is it running?"
            )
        except requests.exceptions.Timeout:
            raise Exception(f"Request to llama.cpp timed out ({self.timeout}s)")
        except Exception as e:
            raise Exception(f"Error calling llama.cpp: {str(e)}")

    @classmethod
    def from_config(cls, **kwargs) -> "LlamaClientKiff":
        """Factory method"""
        return cls(**kwargs)

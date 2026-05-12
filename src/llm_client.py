import os
from pathlib import Path


class LLMClientError(Exception):
    pass


class LLMClient:
    def __init__(self, api_key, model, base_url=None):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url

    def generate(self, prompt):
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise LLMClientError("openai package is not installed.") from exc

        client_args = {"api_key": self.api_key}
        if self.base_url:
            client_args["base_url"] = self.base_url
        client = OpenAI(**client_args)
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": "You write clear manufacturing quality reports for engineering teams.",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content.strip()


def create_llm_client_from_env(env_path=".env"):
    load_env(env_path)

    provider = os.getenv("LLM_PROVIDER", "auto").lower()
    if provider == "deepseek" or (provider == "auto" and os.getenv("DEEPSEEK_API_KEY")):
        return _deepseek_client()
    if provider == "openai" or (provider == "auto" and os.getenv("OPENAI_API_KEY")):
        return _openai_client()
    return None


def load_env(env_path=".env"):
    path = Path(env_path)
    try:
        from dotenv import load_dotenv

        load_dotenv(path)
        return
    except ImportError:
        pass

    if not path.exists():
        return

    for line in path.read_text(encoding="utf-8").splitlines():
        clean = line.strip()
        if not clean or clean.startswith("#") or "=" not in clean:
            continue
        key, value = clean.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def _deepseek_client():
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        return None
    return LLMClient(
        api_key=api_key,
        model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
        base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
    )


def _openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    return LLMClient(
        api_key=api_key,
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        base_url=os.getenv("OPENAI_BASE_URL"),
    )

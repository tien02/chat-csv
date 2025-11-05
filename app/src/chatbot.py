from datetime import datetime

from config.app import settings
from llama_index.core import Settings
from llama_index.llms.ollama import Ollama

from .query_engine import MyPandasQueryEngine

Settings.llm = Ollama(
    model=settings.OLLAMA_MODEL,
    base_url=settings.OLLAMA_BASE_URL,
    request_timeout=120,
    max_new_tokens=256,
    context_window=2048,
    temperature=0.5,
)


class CSVChatbot:
    def __init__(self, csv_file: str):
        import pandas as pd

        self._df = pd.read_csv(csv_file)
        self.query_engine = MyPandasQueryEngine(
            df=self._df,
            verbose=True,
            synthesize_response=True,
            instruction_str=(
                "You are Hermes, a logistics assistant. "
                "Generate simple pandas code to answer queries. "
                "DO NOT use any imports, dunder methods, eval, or private methods. "
                "Use only built-in pandas operations like df.loc, df.groupby, df.mean, df.sum, etc."
                f"Today is {datetime.now().strftime('%Y-%m-%d')}.\n"
                f"This is the dataframe metadata: {str(self._df.info())}\n"
            ),
        )

    def chat(self, query: str) -> str:
        response = self.query_engine.query(query)
        return response.response
